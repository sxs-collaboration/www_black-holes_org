#!/usr/bin/env python

import argparse
from dataclasses import dataclass, field
import json
from pathlib import Path
import re
from textwrap import fill
from warnings import warn

import sxs
import yaml
from yaml import Loader

def has_mathml(s: str) -> bool:
    """True if the argument string contains mathml."""
    return "</math>" in s

# For re_delimit_dollars below. (?<!\\) is a negative lookbehind for a
# backslash, because we only want to match dollar signs that do not follow
# backslashes. In real LaTeX this wouldn't actually work because you can have
# line break (double backslash) characters before a $ delimiter. I don't think
# anybody would really do that in practice (especially for inline math), but
# it's technically allowed. We ignore this possibility... and will eventually
# fix the wrong assumption if it ever actually arises.
dollar_math_pat = re.compile(r'(?<!\\)(\$)(.+?)(?<!\\)(\$)', re.DOTALL)

def re_delimit_dollars(s: str) -> str:
    r"""Try to replace $...$ delimited math with \(...\) in abstracts.
    The arXiv allows math delimited with single dollar signs.  However our
    website uses paired delimiters \(...\).  Attempt to replace dollar sign
    delimited groups appropriately.  If the argument string contains mathml
    tags, do nothing.
    """

    if has_mathml(s):
        return s

    # Pattern.sub with count=0 (default) will already replace every occurence
    # for us. The negative lookbehinds are assertions that don't count as
    # capture groups, which is why we want \2 as the content of the math group
    return dollar_math_pat.sub(r'\\(\2\\)', s)

# The format of the markdown file. Use `format_md` to fill it in.
md_format_str = \
"""---
title: {title_str}
authors:{authors_str}
jref:{jref_str}
doi:{doi_str}
date: {date}
arxiv:{arxiv_str}
insp_recid: {insp_recid}
used_spec:{used_spec_str}
used_spectre:{used_spectre_str}
no_auto_update:{no_auto_update_str}
abstract: |
{abstract_str}
---
"""

@dataclass
class UpdateSummary:
    """Collects what happened while writing INSPIRE records to disk, so that it
    can be reported all at once (e.g. in a PR description) with `to_markdown`.

    `new` and `updated` hold (texkey, description) pairs; `ignored` holds the
    list of texkeys of each ignored record; `problems` holds warning strings;
    `unchanged` counts records whose files were already up to date."""
    new: list = field(default_factory=list)
    updated: list = field(default_factory=list)
    ignored: list = field(default_factory=list)
    problems: list = field(default_factory=list)
    unchanged: int = 0

    def problem(self, msg):
        """Record a problem, and also emit it as a warning."""
        warn(msg)
        self.problems.append(msg)

    def to_markdown(self):
        """Format the summary as markdown, with each category sorted by texkey
        and the ignored papers folded away in a <details> element."""
        def entries(pairs):
            return "\n".join(f"- `{texkey}`: {desc}"
                             for texkey, desc in sorted(pairs))

        sections = ["## Summary of changes"]
        if self.problems:
            sections.append(f"### Problems ({len(self.problems)})\n\n"
                            + "\n".join(f"- {p}" for p in self.problems))
        if self.new:
            sections.append(f"### New papers ({len(self.new)})\n\n"
                            + entries(self.new))
        if self.updated:
            sections.append(f"### Updated papers ({len(self.updated)})\n\n"
                            + entries(self.updated))
        if not (self.problems or self.new or self.updated):
            sections.append("No new or updated papers.")
        if self.unchanged:
            sections.append(f"{self.unchanged} other paper(s) from INSPIRE "
                            "were already up to date.")
        if self.ignored:
            ignored = "\n".join("- " + ", ".join(f"`{k}`" for k in texkeys)
                                for texkeys in sorted(self.ignored))
            sections.append(
                "<details>\n<summary>Ignored papers "
                f"({len(self.ignored)}), found in the papers-to-ignore list"
                f"</summary>\n\n{ignored}\n\n</details>")
        return "\n\n".join(sections) + "\n"

def describe(resp):
    """Short description of an INSPIRE record: title and first author."""
    md = resp['metadata']
    authors = md['authors']
    etal = " et al." if len(authors) > 1 else ""
    return f"\"{md['titles'][0]['title']}\" by {authors[0]['full_name']}{etal}"

def yaml_str(s):
    """Quote a string as a YAML double-quoted scalar, escaping any quotes,
    backslashes, etc. Every JSON string is a valid YAML double-quoted string,
    and plain text comes out as just "text"."""
    return json.dumps(str(s), ensure_ascii=False)

def format_abstract(abstract):
    """Wrap an abstract as the indented body of the `abstract: |` block in
    md_format_str. Never breaks lines at hyphens, since the line breaks render
    as spaces on the site (e.g. "black- hole")."""
    return fill(abstract,
                initial_indent='  ',
                subsequent_indent='  ',
                break_long_words=False,
                break_on_hyphens=False)

def format_authors(authors):
    """Format a list of author names as the value of the `authors:` key in
    md_format_str: a single quoted string for one author, otherwise a YAML
    list, one per line."""
    if len(authors) == 1:
        return f" {yaml_str(authors[0])}"
    return "\n" + "\n".join([f"  - {yaml_str(a)}" for a in authors])

def format_jref(pub_infos):
    """Format a journal reference like 'Phys.Rev.D 114, 064077 (2026)' from a
    list of INSPIRE publication_info entries. Uses the first entry that names a
    journal, preferring ones that aren't errata, and only includes the parts
    that are present. Returns '' if no entry names a journal (e.g. the only
    entry is a conference record)."""
    journal_infos = [p for p in pub_infos if p.get('journal_title')]
    if not journal_infos:
        return ''
    p = next((p for p in journal_infos if p.get('material') != 'erratum'),
             journal_infos[0])

    ref = p['journal_title']
    if p.get('journal_volume'):
        ref += f" {p['journal_volume']}"
    # Some journals use article IDs, others page numbers
    page = p.get('artid') or p.get('page_start')
    if page:
        ref += f", {page}"
    if p.get('year'):
        ref += f" ({p['year']})"
    return ref

def opt_str(s):
    """Format an optional string value for md_format_str: ' "s"' if present,
    otherwise '' (an empty YAML value)."""
    return f" {yaml_str(s)}" if s else ""

def format_md(paper):
    """Produce the markdown file contents for a paper from a dict of its front
    matter values, with the same keys as the file (e.g. as loaded from an
    existing file with yaml). Missing optional values are left empty."""
    authors = paper['authors']
    # A single author is stored as a plain string rather than a list
    if isinstance(authors, str):
        authors = [authors]
    no_auto_update = paper.get('no_auto_update')
    return md_format_str.format(
        title_str=yaml_str(paper['title']),
        authors_str=format_authors(authors),
        jref_str=opt_str(paper.get('jref')),
        doi_str=opt_str(paper.get('doi')),
        date=paper['date'],
        arxiv_str=opt_str(paper.get('arxiv')),
        insp_recid=paper['insp_recid'],
        used_spec_str=" true" if paper.get('used_spec') else "",
        used_spectre_str=" true" if paper.get('used_spectre') else "",
        no_auto_update_str=(f" [{', '.join(no_auto_update)}]"
                            if no_auto_update else ""),
        abstract_str=format_abstract(paper.get('abstract') or ''),
    )

def insp_resp_to_md(resp, existing=None):
    """Take a single JSON response from INSPIRE (one element of the list
    returned by `sxs.utilities.inspire.query`) and produce a markdown string to
    be written to a file. `existing` is the front matter of the paper's file
    already on disk, if any: its used_spec and used_spectre flags are kept, as
    are the values of any fields listed in its `no_auto_update`."""

    iid = resp['id']
    md = resp['metadata']
    if (len(md['texkeys']) > 1):
        warn(f"More than 1 texkeys in {iid}; using first.")
    if (len(md['titles']) > 1):
        warn(f"More than 1 titles in {iid}; using first.")
    paper = {
        'title': md['titles'][0]['title'],
        'authors': [a['full_name'] for a in md['authors']],
        'jref': format_jref(md.get('publication_info', [])),
        'date': md['earliest_date'],
        'insp_recid': iid,
    }
    if 'arxiv_eprints' in md:
        if (len(md['arxiv_eprints']) > 1):
            warn(f"More than 1 arxiv #s in {iid}; using first.")
        paper['arxiv'] = md['arxiv_eprints'][0]['value']
    if 'dois' in md:
        if (len(md['dois']) > 1):
            warn(f"More than 1 dois in {iid}; using first.")
        paper['doi'] = md['dois'][0]['value']
    if 'abstracts' in md:
        if (len(md['abstracts']) > 1):
            warn(f"More than 1 abstracts in {iid}; using first.")
        paper['abstract'] = re_delimit_dollars(md['abstracts'][0]['value'])
    else:
        # Somehow there are INSPIRE records without abstracts... emit a warning
        # but continue with empty abstract string.
        warn(f"No abstract for {iid}; using empty string.")

    if existing:
        # Keep the flags and any hand-edited fields from the file on disk
        for key in ['used_spec', 'used_spectre', 'no_auto_update',
                    *(existing.get('no_auto_update') or [])]:
            paper[key] = existing.get(key)

    return format_md(paper)

def write_insp_resp_to_md(responses, summary=None, check_recids=True):
    """Take a JSON response from INSPIRE (e.g. return from
    `sxs.utilities.inspire.query`) and write it to a bunch of .md files.
    Record what was done in `summary` (an UpdateSummary; a new one is made if
    not given), and return it."""

    if summary is None:
        summary = UpdateSummary()

    if check_recids:
        import glob
        from paperStats import loadYamlMD

        paperPaths = glob.glob("*.md")
        yamlMD = loadYamlMD(paperPaths)
        recids = set([ v['insp_recid'] for _, v in yamlMD.items() ])

    for resp in responses:
        md = resp['metadata']
        # If there's no texkey, we don't know what to do
        if 'texkeys' in md and (len(md['texkeys']) > 0):
            texkey = md['texkeys'][0]
        else:
            summary.problem(f"Didn't find a texkey in {resp['id']}; skipping!")
            continue

        # Keep some values (used_spec, etc.) from the file on disk, if any
        existing = None
        md_file = Path(f"{texkey}.md")
        if md_file.exists():
            try:
                existing = yaml.load_all(md_file.read_text(),
                                         Loader=Loader).send(None)
            except:
                summary.problem(f"Couldn't read `{md_file}` as yaml")

        if check_recids and (resp['id'] in recids):
            if not md_file.exists():
                summary.problem(
                    f"recid {resp['id']} in file OTHER than `{texkey}.md`")

        new_text = insp_resp_to_md(resp, existing)
        if not md_file.exists():
            summary.new.append((texkey, describe(resp)))
        elif md_file.read_text() != new_text:
            summary.updated.append((texkey, describe(resp)))
        else:
            summary.unchanged += 1
            continue
        md_file.write_text(new_text)

    return summary

############################################################

if __name__ == "__main__":
    help = """Query INSPIRE and emit some MD files"""
    parser = argparse.ArgumentParser(
        description=help, formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument(
        "query",
        help=(
            "INSPIRE query. Typical queries might be (with the quotes):\n - 'a"
            " Last, First'\n - 't Part of Title'\n - 'texkey"
            " Lovelace:2024wra'\n - 'eprint 2410.00265'\n - 'aff Caltech and a"
            " Last, First'\nSee"
            " https://help.inspirehep.net/knowledge-base/inspire-paper-search/"
            " for more detailed queries."
        ),
    )

    args = parser.parse_args()
    summary = write_insp_resp_to_md(sxs.utilities.inspire.query(args.query))
    print(summary.to_markdown(), end="")
