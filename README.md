# PhotoMind Languages

**[日本語](https://raw.githubusercontent.com/WanX609/PhotoMind-Languages/main/plugins/photomind.languages.ja.pmpack) · [한국어](https://raw.githubusercontent.com/WanX609/PhotoMind-Languages/main/plugins/photomind.languages.ko.pmpack)** ⸱ [PhotoMind](https://github.com/WanX609/PhotoMind)

Install either language independently. English and Simplified Chinese are included in PhotoMind. macOS ships native translations and follows the app language in System Settings.

### Windows

1. Open **Plugins** with **Ctrl+Shift+X**. Pick 日本語 or 한국어, review the publisher and install. Offline, use **Install from file** with the corresponding signed file above.
2. Click **Enable**, then **Display language**. Choose the language and reopen PhotoMind.
3. Use **Plugins** to check for updates or roll back each language. New text takes effect at the next launch and never interrupts a painting.

**Older clients** that show one combined entry can keep the [Japanese and Korean pack](https://raw.githubusercontent.com/WanX609/PhotoMind-Languages/main/plugins/photomind.languages.pmpack). On hosts with separate entries, a single-language pack takes priority only for its language. The combined pack can continue to supply the other one. Install and enable the replacement before removing the old pack.

**日本語**　「プラグイン」で言語パックをインストールし、有効にします。「設定 → 外観 → 表示言語」で「日本語」を選び、PhotoMind を再起動してください。

**한국어**　플러그인에서 언어 팩을 설치하고 활성화하세요. 설정 → 화면 설정 → 표시 언어에서 한국어를 선택한 뒤 PhotoMind를 다시 시작하세요.

**简体中文**　在 Windows 的「插件」中安装并启用语言包，点「显示语言」选择日语或韩语，重新打开 PhotoMind。也可以在「设置 → 外观」切换。停用语言包会保留工程和语言偏好。

### What gets installed

Each package contains a manifest and one UTF-8 message catalog. It has no worker, commands, network access or document permissions. PhotoMind verifies the publisher signature. At startup it selects one translation and uses English for missing entries. It does not rewrite existing layer names, artwork, history, Agent instructions or file paths.

### Contribute

Edit [Japanese](plugins/languages-ja/languages/ja.json) or [Korean](plugins/languages-ko/languages/ko.json) and run `python check.py` with Python 3.10+. Keep each Chinese source key and all numbered placeholders. Placeholders can move to fit the grammar. Use plain text and short labels. For context, see the [host localization guide](https://github.com/WanX609/PhotoMind/blob/main/docs/LOCALIZATION.md).

Send source edits only. The maintainer uses the [host packer](https://github.com/WanX609/PhotoMind/blob/main/scripts/pack_plugin.py) and signs the release outside the repository. `python check.py --published` compares each checked-in package with its source. PhotoMind verifies the signature during installation.

[MIT](LICENSE)
