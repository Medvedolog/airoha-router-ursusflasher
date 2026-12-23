# Archived UrsusBoot source snapshot

This subdirectory contains a **historical embedded UrsusBoot source/build snapshot**. Its `VERSION` currently reads `0.1.0-alpha5-UBIUX1-TEST61`; that is the version of the snapshot, **not** the version of the UrsusBoot binary selected for current installation.

**Production source of truth:** [`config/URSUSBOOT_PIN.json`](../config/URSUSBOOT_PIN.json) pins [`Medvedolog/airoha-ursusboot@e27da4f7`](https://github.com/Medvedolog/airoha-ursusboot/commit/e27da4f7dac5d93af26b44ae4b0d60acea2aae74), version **`0.1.0-alpha5-t80`**, for both MD and MF. Current installer kit: [UrsusFlasher 0.2.80-dev R2/test27](https://github.com/Medvedolog/airoha-router-ursusflasher/releases/tag/v0.2.80-r2-test27).

Do **not** change this legacy `VERSION` to T80 without replacing/rebuilding and independently verifying the entire embedded source snapshot: that would relabel TEST61 bytes as T80 and break provenance. Installers must select by the pinned manifest and SHA256-verified release payloads, not by this file.

---

# Архивная копия исходников UrsusBoot

Этот каталог содержит **историческую встроенную копию** исходников/сборки UrsusBoot. `ursusboot/VERSION` = `0.1.0-alpha5-UBIUX1-TEST61` обозначает именно эту копию, а **не** загрузчик, установленный актуальным UrsusFlasher.

Актуальный загрузчик — **UrsusBoot T80**, коммит `e27da4f7`, закреплён в [`config/URSUSBOOT_PIN.json`](../config/URSUSBOOT_PIN.json) для обеих Nokia MD/MF. Последний комплект: [UrsusFlasher R2/test27](https://github.com/Medvedolog/airoha-router-ursusflasher/releases/tag/v0.2.80-r2-test27).

Нельзя просто поменять `VERSION` на T80: это создало бы ложную маркировку старых исходников. При установке ориентируйтесь на PIN, манифест и контрольные суммы артефактов релиза.
