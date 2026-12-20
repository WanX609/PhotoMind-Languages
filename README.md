# PhotoMind Languages

**日本語 · 한국어** ⸱ [Download signed pack](https://github.com/WanX609/PhotoMind-Languages/releases/latest/download/photomind.languages.pmpack) ⸱ [PhotoMind](https://github.com/WanX609/PhotoMind)

The official Japanese and Korean interface pack for PhotoMind on Windows. One download adds both languages. The host already includes English and Simplified Chinese. macOS ships its own smaller set of native resources and follows your app language in System Settings.

### Windows · PhotoMind 0.18.0+

1. Open **Plugins** with **Ctrl+Shift+X**. Download the language pack, review its publisher and install it. Offline, use **Install from file** and select `photomind.languages.pmpack`.
2. Click **Enable**, then **Display language**. Choose 日本語 or 한국어 and reopen PhotoMind.
3. Check for updates or roll back in **Plugins**. Only the next launch uses the new translation, so a painting in progress stays open.

**日本語**　「プラグイン」で言語パックをインストールし、有効にします。「設定 → 外観 → 表示言語」で「日本語」を選び、PhotoMind を再起動してください。

**한국어**　플러그인에서 언어 팩을 설치하고 활성화하세요. 설정 → 화면 설정 → 표시 언어에서 한국어를 선택한 뒤 PhotoMind를 다시 시작하세요.

**简体中文**　在 Windows 的「插件」中安装并启用语言包，点「显示语言」选择日语或韩语，重新打开 PhotoMind。也可以在「设置 → 外观」切换。停用语言包会保留工程和语言偏好。

### What gets installed

The package contains a manifest and two UTF-8 message catalogs. It has no worker, commands, network access or document permissions. PhotoMind verifies the publisher signature. At startup it selects one translation and uses English for missing entries. It does not rewrite existing layer names, artwork, history, Agent instructions or file paths.

### Contribute

Edit [Japanese](plugins/languages/languages/ja.json) or [Korean](plugins/languages/languages/ko.json) and run `python check.py` with Python 3.10+. Keep each Chinese source key and all numbered placeholders. Placeholders can move to fit the grammar. Use plain text and short labels. For context, see the [host localization guide](https://github.com/WanX609/PhotoMind/blob/main/docs/LOCALIZATION.md).

Send source edits only. The maintainer uses the [host packer](https://github.com/WanX609/PhotoMind/blob/main/scripts/pack_plugin.py) and signs the release outside the repository. `python check.py --published` compares the checked-in package with both catalogs. PhotoMind verifies the signature during installation.

[MIT](LICENSE)
