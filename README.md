# Archive of the transient-search repository

`WVURAIL/transient-search` held notebooks for finding pulsars and fast radio bursts until December 23, 2026. Before December 22 it was called `radio-research-software`.
They are now on the `new-site` branch of `gr-transient`.

This commit keeps the repository's complete history, 711 commits, with its branches and pull requests.
It also keeps 33 drafts and test versions that nothing uses; `git log` shows them.
Ordinary clones do not download it. To get all of it (about 120 MB):

```sh
git init transient-search-archive
cd transient-search-archive
git fetch https://github.com/WVURAIL/gr-transient.git refs/archive/transient-search/2026-12-23
git log FETCH_HEAD
```

| File | What it is |
| --- | --- |
| `pull-requests.json` | The pull requests, with their texts |
| `issues.json` | The issues |
| `commit-ids.txt` | Which commit here is which original commit. The files are identical. An email address was replaced, which gives a commit and all later ones new IDs. Commits that are not listed kept theirs |

## Browse the files

| Branch or pull request | Its files |
| --- | --- |
| `main` branch | [dd6a886](https://github.com/WVURAIL/gr-transient/tree/dd6a886b6feab1beefd980b2f83c528e87b14b6f) |
| `archive/gr-radio_astro/2026-12-16` tag | [cae4918](https://github.com/WVURAIL/gr-transient/tree/cae4918876aa40c3b38cbc92e7406b0307a4c5c5) |
| `archive/gr-radio_astro/wiki/2026-12-16` tag | [9e5cf98](https://github.com/WVURAIL/gr-transient/tree/9e5cf983ae9aa43456b1c2b53815ebd2764c34a4) |
| `pinned-1c2f2e2aab71` tag | [1c2f2e2](https://github.com/WVURAIL/gr-transient/tree/1c2f2e2aab7117c9347a9714ee5ff5bf06e6a7e8) |
| `pinned-631767cf1c5d` tag | [631767c](https://github.com/WVURAIL/gr-transient/tree/631767cf1c5db42d694749eaa253a76d010da4e7) |
| `pinned-8c6379bf822f` tag | [8c6379b](https://github.com/WVURAIL/gr-transient/tree/8c6379bf822f6c80cd8882c2419eda626cdeb211) |
| `pinned-9f8806dfbb83` tag | [9f8806d](https://github.com/WVURAIL/gr-transient/tree/9f8806dfbb83676b6c3800bae80cf8b55356ada7) |
| `pinned-dd05ed472d23` tag | [dd05ed4](https://github.com/WVURAIL/gr-transient/tree/dd05ed472d2353a876125ffdec5bb843e46b6379) |
| `pinned-def366c4f442` tag | [def366c](https://github.com/WVURAIL/gr-transient/tree/def366c4f442513409bea91d94e70dae39a9b967) |
| `pinned-df69695605a5` tag | [df69695](https://github.com/WVURAIL/gr-transient/tree/df69695605a5e21a513135a85c718bdd4d35414d) |
| `pinned-e66fd1b86dcf` tag | [e66fd1b](https://github.com/WVURAIL/gr-transient/tree/e66fd1b86dcfb2cd8ecabf04437fdede4280c90b) |
| Pull request 3: Drop link to the deleted memos repo | [94e7496](https://github.com/WVURAIL/gr-transient/tree/94e7496bd566f11bd7a4f16432d2fc849fd51e4d) |
| Pull request 4: Import the remaining memos and interferometry notebook | [58e1cc1](https://github.com/WVURAIL/gr-transient/tree/58e1cc15ae1bd2bf5a34cb95582127c147db7077) |
| Pull request 5: Fix observing notes link | [753ca47](https://github.com/WVURAIL/gr-transient/tree/753ca47820eca279896a6dca65ed0c6913fa6c57) |
| Pull request 6: Add the gr-transient project page to the docs | [cfbae8c](https://github.com/WVURAIL/gr-transient/tree/cfbae8c10c7df64e415b7012dce630b3c4cbb07c) |
| Pull request 7: Import the remaining gr-transient notebooks and plots | [2a0a0df](https://github.com/WVURAIL/gr-transient/tree/2a0a0df04f066c354a0265051d933ddb10195803) |
| Pull request 8: Plain wording in notes and comments | [b634890](https://github.com/WVURAIL/gr-transient/tree/b634890bc6f4e73d99d4a8e7823781d1c8be49c6) |
| Pull request 9: Keep the NSF observing notes in this repository | [557ae23](https://github.com/WVURAIL/gr-transient/tree/557ae23b9f9bd13109444dfee28801294861ac00) |
| Pull request 10: Make the GNU Radio scripts run on Python 3.12 | [612dc01](https://github.com/WVURAIL/gr-transient/tree/612dc01d2289605023b20653567a45a78b5ad536) |
| Pull request 11: Update the older NSF programs to Python 3.12 | [130de06](https://github.com/WVURAIL/gr-transient/tree/130de06de07167fb71698ffdd9eee8f1c1449f72) |
| Pull request 12: Move the older SDRplay and Pluto programs to the current radio drivers | [331679d](https://github.com/WVURAIL/gr-transient/tree/331679de701f8d30e39b2bd2ccce773b9c9ed9eb) |
| Pull request 13: Convert the SDRplay 90, Pluto histogram and Ping graphs to GNU Radio 3.10 | [105dd4b](https://github.com/WVURAIL/gr-transient/tree/105dd4bcce33d52db10374973de3a0f904f6bed2) |
| Pull request 14: Convert the Detect 60 variants and the vector demo to GNU Radio 3.10 | [c313776](https://github.com/WVURAIL/gr-transient/tree/c313776cc9f642fb9f9f517cbe0dd2a34acdc3aa) |
| Pull request 15: Stop the bench window variable depending on itself | [a56029b](https://github.com/WVURAIL/gr-transient/tree/a56029bd14d53449f40dd71111807a70eb496b1c) |
| Pull request 16: Port the transient bench graphs to GNU Radio 3.10 | [a5b84f7](https://github.com/WVURAIL/gr-transient/tree/a5b84f7a158cb256e3722b659f2a0a1de889c8ac) |
| Pull request 17: Update legacy_bench.py to Python 3 and GNU Radio 3.10 | [b97265b](https://github.com/WVURAIL/gr-transient/tree/b97265b68d461f4dc64391dd78cee674607e44aa) |
| Pull request 18: Add a Python 3 copy of the interferometry notebook and fix lines() | [b407bd2](https://github.com/WVURAIL/gr-transient/tree/b407bd24e4d75d410ecfd4932304aa4e8c1cadc0) |
| Pull request 19: Add a Python 3 copy of the bench notebook | [ef8c97c](https://github.com/WVURAIL/gr-transient/tree/ef8c97ce41e7069c32044acae65058225e87ed74) |
| Pull request 20: Use inline plots in the transient example notebooks | [59352bf](https://github.com/WVURAIL/gr-transient/tree/59352bfe6b4128fe602fbbe317174f0ba717eeca) |
| Pull request 21: Make the transient example notebooks run from top to bottom | [b625685](https://github.com/WVURAIL/gr-transient/tree/b6256850539fa1f2a44d2dc8f7ab623120ab70dc) |
| Pull request 22: Add Python 3 copies of three early transient notebooks | [5897f82](https://github.com/WVURAIL/gr-transient/tree/5897f820149801bcf92b071d8d3d5c6328ebe5ba) |
| Pull request 23: Install steps that also work on Ubuntu 22.04 | [079b5bb](https://github.com/WVURAIL/gr-transient/tree/079b5bb7bb609ee23edef369d322604b7f7862f3) |
| Pull request 24: Name Ubuntu 26.04 in the install steps | [f72f700](https://github.com/WVURAIL/gr-transient/tree/f72f7001bd24c57617af898105e44a34a19dc095) |
| Pull request 25: Keep only the pulsar and FRB search here | [af31d03](https://github.com/WVURAIL/gr-transient/tree/af31d03089c6920d41fcaace9e5783f595c154c2) |
| Pull request 26: Move the GNU Radio graphs to gr-rail | [1bbb2af](https://github.com/WVURAIL/gr-transient/tree/1bbb2afa5ef10229035ced4b5ed0584afba4cb41) |
