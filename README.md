# Uma Musume Reference

An auditable, reorganized documentation site derived from the supplied 16 July
2026 snapshot of [Erzzy's published Uma Musume Reference document](https://docs.google.com/document/d/1gncv7xlmxx0oi2dear8gmkb8p9bbhcwghljovbyaxeo).

## Source, attribution, and licence

Erzzy is the original reference-document author and compiler. The source links
to [Erzzy's Ko-fi](https://ko-fi.com/erzzy); please support the original work
there if you can. This site preserves the named Project L'Arc guide attribution
to celery and the Technical Information attribution to KuromiAK.

The adapted written content is available under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).
Third-party game artwork, screenshots, trademarks, and externally linked
resources are excluded and remain subject to their respective owners' terms.
See [Credits and Licence](docs/credits-license.md) and [LICENSE](LICENSE).

## Building and publishing

Install the pinned runtime and development dependencies, then run checks
equivalent to those used by the GitHub Pages workflow:

```powershell
python -m pytest -q
python -m scripts.audit_migration --inventory data/source-inventory.json --map data/source-map.yml --docs docs
python -m scripts.site_tasks html
```

The workflow publishes only the verified `docs/_build/html` artifact when it
runs on `main` or is started manually. GitHub Pages must be configured to use
GitHub Actions before a repository deployment can occur.
