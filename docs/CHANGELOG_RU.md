# 23 декабря 2026 — восстановлена доступность закреплённых артефактов T80 для CI

- `config/URSUSBOOT_PIN.json`: тот же UrsusBoot `e27da4f7` / `0.1.0-alpha5-t80`, но свежая подтверждённая сборка [Actions 50664062407](https://github.com/Medvedolog/airoha-ursusboot/actions/runs/50664062407), поскольку старый run 37288451919 более не содержит артефактов.
- CI сначала читает закреплённый Actions-артефакт; после окончания его срока хранения использует постоянные ZIP из [релиза T80](https://github.com/Medvedolog/airoha-ursusboot/releases/tag/v0.1.0-alpha5-t80) с обязательной проверкой SHA256 перед распаковкой. После распаковки выполняется существующая проверка `PROVENANCE.json` и бинарных компонентов обеих платформ.
- При независимой проверке опубликованных ZIP обнаружено, что **бинарники декабрьской сборки отличаются от октябрьской, несмотря на одинаковый исходный коммит**: MD `ursusboot-update.fip` — 503808 байт, SHA256 `e030315bcdce44c6614e9561a1bafd34a878337526040b71d2da30375e58f8c3`; MF — 327318 байт, SHA256 `7ea0707da35e5e1ebdde4cb2d265c4192fe1f4d2947da1d4dd343f2680e1f1f6`. Пин обновлён именно по фактическим данным **релиза от 20.12.2026**. Бинарная эквивалентность старой и новой сборок не предполагается; аппаратную приёмку нельзя переносить автоматически.
- Замена источника не меняет исходники U-Boot и политику NAND, но **меняет закреплённые бинарные FIP** относительно прежнего октябрьского пина. Перед аппаратной записью проверяйте SHA256 конкретного образа.

# 0.2.80-dev R2 / test27 — T80, 20 декабря 2026

- **RELEASE / CI PASS.** [UrsusFlasher R2/test27](https://github.com/Medvedolog/airoha-router-ursusflasher/releases/tag/v0.2.80-r2-test27) — последняя опубликованная тестовая сборка. Полный `Ursus-T80-MD-MF-R2-test27.zip` и автономный `UrsusFlasher-0.2.80-dev-R2.zip` содержат необходимые файлы MD/MF. Python 3.12+ требуется на ПК, pip не нужен.
- **Синхронизация загрузчика.** В `config/URSUSBOOT_PIN.json` закреплён [UrsusBoot T80](https://github.com/Medvedolog/airoha-ursusboot/releases/tag/v0.1.0-alpha5-t80), коммит `e27da4f7dac5d93af26b44ae4b0d60acea2aae74`, для MD и MF. Профили и FIP-проверки основаны на едином исходном коммите. `ursusboot/VERSION` = `TEST61` относится к историческому встроенному дереву, **не** к используемому production T80.
- **Исправление T80.** Исключены новые записи OpenWrt в stock-layout: его raw `u-boot-env` использует тот же eraseblock, что хвост постоянного UrsusBoot. Существующая stock-layout OpenWrt — только источник резервного копирования/диагностики/восстановления/миграции в UBI. ONE-CLICK устанавливает OpenWrt UBI.
- **R2 — только Nokia MD:** отдельный RAM-образ `backup-r1` с BusyBox для UART-резервирования; исправлена ложная диагностика отсутствующего `dd` из-за `--list`. Синтетическая передача и восстановление передачи проверены в QEMU/TFTP. Это не аппаратная проверка.
- **По сообщениям оператора от 23.12.2026:** есть успешные установки T80 на заводскую Nokia XG-040G-MD. До проверки точной версии ZIP и полных журналов статус — **USER-REPORTED SUCCESS / HW EVIDENCE PENDING**, не окончательный `HW PASS` именно R2/test27. MF, backup-r1, BootROM и destructive recovery остаются без аппаратной приёмки текущего релиза.
- **Ссылки:** [Скачать R2/test27](https://github.com/Medvedolog/airoha-router-ursusflasher/releases/tag/v0.2.80-r2-test27); [UrsusBoot T80](https://github.com/Medvedolog/airoha-ursusboot/releases/tag/v0.1.0-alpha5-t80); [инструкция RU](INSTRUCTIONS_RU.md) / [EN](INSTRUCTIONS_EN.md); [English changelog](CHANGELOG_EN.md). Не используйте RAM FIP как постоянный загрузчик.

# 0.2.71 PUBLIC TEST — UrsusBoot t71 для MD и MF

- Закреплён **UrsusBoot `0.1.0-alpha5-t71`** (`96a2777e`) для XG-040G-MD и XG-040G-MF.
- WebFailsafe после перехода на UBI больше не показывает ложные «том fip/fit отсутствует» и «UBI не подключена»; после перезагрузки в OpenWrt открытая вкладка сообщает об этом вместо 404 (t68).
- Ремонт UBI `fip` из WebFailsafe: при отсутствующем, битом или нечитаемом `fip` кнопка **«Восстановить UrsusBoot»** записывает проверенный UrsusBoot через `fip.new` с контрольным чтением; `fip.old` сохраняется, битый `fip` уходит в `fip.bad`; при нехватке места на UBI битый `fip` удаляется, целый чужой FIP — никогда (t69–t71). Обновление OpenWrt при неисправном `fip` отказывает с `BOOTLOADER_REPAIR_REQUIRED`.
- MF получил канонический `ursusboot-update.fip` (тот же BL33, что и `u-boot.runtime.lzma`), комплект его проверяет.
- ONE-KEY: при неудачном входе в Web UI Nokia показывается настоящая причина (обычно открытая вкладка браузера) вместо `model=UNKNOWN`.
- Аппаратная приёмка: XG-040G-MD — ONE-KEY с UrsusBoot и ONE-KEY Vanilla (STOCK → UrsusBoot → UBI → Vanilla, заводской MAC сохранён) на t71. Ремонт `fip` на железе ещё не проверялся.

# 0.2.67 PUBLIC TEST — укреплён bootstrap UID 0 на Nokia STOCK

- Установочные ONE-CLICK/EXPERT пути для **MD и MF** теперь при необходимости сами включают FTP через штатный Web UI, если без сервисного аккаунта нельзя получить подтверждённый UID 0.
- После включения FTP реквизиты перечитываются из Web UI, Telnet открывается заново и проверяется реальный `su user_ftp -> id -u == 0`. Samba/`samba_anony` используется только как второй fallback, если FTP не помог.
- Обязательный полный stock backup больше не блокирует установку на устройстве, где FTP изначально выключен.
- Read-only резервное копирование остаётся действительно read-only по сервисам: оно не включает Telnet/FTP/Samba, а повторное подключение после сетевого сбоя теперь наследует исходный запрет на provisioning.
- Добавлен отдельный regression selftest для MD/MF и матрица host Python 3.12 / 3.13 / 3.14.
- В текущем PUBLIC TEST закреплён **UrsusBoot 0.1.0-alpha5-t67**: исправлены ложный post-migration `UBI_ATTACH_FAILED`, журналирование Web reboot и bounded retry/fallback перезагрузки. CI PASS t67 не является новой аппаратной приёмкой этих исправлений.

# Development checkpoint — Vanilla pregnant item 4 / MD stock fallback / OEM FIT carrier (2026-09-22)

- EXPERT пункт 4 переведён на полный автономный путь `stock tcboot -> stock-compatible SLOT2 -> ARM64 handoff shim -> RAM-only UrsusBoot -> pregnant OpenWrt initramfs -> stage2 -> canonical UBI -> pinned UnameOne -> Vanilla FIP -> BL2 LAST`. Persistent UrsusBoot в конечной Vanilla-системе не остаётся.
- До первой разрушительной операции сохраняется заводской Nokia A/B rollback: `mtd14/nsb_master` не трогается, selector переводится только на SLOT2, а transient handoff при возврате из `bootm` выполняет `reset`, чтобы stock `tcboot` мог расходовать retry counter и вернуться на MASTER/SLOT1.
- Stage2 имеет явную destructive boundary: до первого `ubiformat` ошибка приводит к reboot через stock tcboot; после начала destructive стадии автоматический stock rollback запрещён.
- Для MD используется аппаратно доказанный TRANSITION2-style stock envelope: сохраняются FIP/HDR2, `conf@1`, stock FDT/filesystem topology; заменяется только `kernel@1` handoff + compression/hash. Внутренний pregnant OpenWrt FIT остаётся в native upstream naming.
- Pinned production child: UnameOne Edition 2026-09-16. MD UBI sysupgrade SHA256 `9b1f0899ca4ef610f6d87e8572d369adb420f104bda667556e8a0b5979f066dd`; MF SHA256 `21dcf4c6ca64ea0c5bc3d601e4a8f99a3f002371b873f399f622cbd9223fd1d1`.
- Первый реальный Fudan MD прогон нового FULL-кита успешно снял и restore-валидировал полный stock backup `mtd0..mtd16`, после чего корректно остановился **до любой записи NAND** на ложном host-side gate `stock FIT/NT-FW size mismatch: fit=0x70d018 nt_payload=0x2058127`.
- Причина gate признана архитектурной ошибкой: равенство `FIT totalsize == весь NT-FW payload` описывало частную упаковку одного OEM-образца, а не инвариант безопасности. Gate удалён commit `22499840065a067ca0eec02186b16ad2e115bea0`.
- Stock wrapper теперь допускает FIT меньше NT-FW carrier и поддерживает inline/external image data через `data`, `data-position` и `data-offset`, при этом сохраняет byte-identical invariant для всех байтов вне разрешённых полей `kernel@1` / compression / hash.
- Regression test для OEM FIT trailing payload добавлен commit `42efabbeb433621c94c2c79f1a1a146a9668065e`.
- Exact GitHub Actions run `35625391866` для SHA `42efabbeb433621c94c2c79f1a1a146a9668065e` завершён `SUCCESS`; все шаги Vanilla pregnant MD+MF build прошли. FULL artifact `10652380364`, digest `sha256:413d77e9fd4038e2e9474802386b70098db95e637f9ece8d8842083f5d9d74ec`. Это **CI PASS, не HW PASS**.
- XG140-specific automatic workflows остаются на паузе/manual-only. Отдельный общий `Airoha multimodel public test` на этом SHA завершился failure и не считается доказательством или опровержением item 4 MD pregnant path.
- README UrsusFlasher дополнен аварийным playbook: захват UrsusBoot Recovery кнопкой Reset, преддеструктивный stock A/B fallback, one-shot initramfs из Web, SSH-диагностика, stock SLOT selector через root Telnet и BootROM/UART recovery.
- Политика новых preflight/gates ужесточена в обратную сторону: разрешены только проверки, которые доказывают безопасную цель/диапазон записи, identity/profile, preservation invariants и readback. Запрещено превращать частные байтовые особенности одного stock dump в обязательный gate без доказанной safety-роли.

# Development checkpoint — XG140 NATIVE1 / stock access RE (2026-09-14)

- Добавлен отдельный XG-140G-MD development path на ветке `feature/xg140-ursusboot-ram-recovery`; `main` и опубликованный MD/MF production contract не менялись.
- На физическом Bell/Nokia XG-140G-MD подтверждены `XG140GMC2P5G`, AN7581DT, 512 MiB DDR4-2666 и SkyHigh S35ML02G3 256 MiB; снят полный restore-grade backup до persistent XG140 экспериментов.
- OpenWrt XG140 initramfs уже загружен на железе: `bell,xg-140g-md`, target `airoha/an7581`, Linux 6.18.36; EN8811H 2.5G Ethernet и USB xHCI работают. Production MAC/voice support остаются отдельными задачами.
- После ошибочной записи XG-040G-MD образа stock tcboot XG140 остаётся живым, но stock slot payload validation падает; поэтому recovery architecture — tcboot UART/XMODEM -> XG140 UrsusBoot RAM -> persistent UrsusBoot -> правильный XG140 OpenWrt.
- Forensics native `mtd0`: размер `0x80000`, FIP начинается с physical `0x800`, protected stock env — `0x7c000..0x7ffff`; BootROM prefix SHA256 `82830140f4f8842702d0569065c27071b7cc24e0876e6c487cb4d9d81c294dd7`, TB_FW SHA256 `07c9e1542a3de845055faa2244bbd07adc8c5a136811a61a0d678ec8fff5ee5e`.
- Persistent field FIP переведён на **native donor**: `xg140_native_persistent_install.py` строит hybrid из `mtd0_bootloader.bin(.gz)` этого же аппарата, заменяя только NT_FW/BL33 и checksum; остальные native FIP entries проверяются byte-for-byte. XG-040 donor для field FIP больше не нужен.
- GitHub Actions run `34786299472` завершился `SUCCESS`; artifact `ursusboot-xg140-native1-4fb0dc93a044e1b87d92ad0f80f545ffdcfa9bce`, digest `sha256:49a17e1de24ab55ac82547e2946a9ac2d45d84758a320e2371efd18a49d5de47`.
- Разобран XG140 stock config/service path: `TeleComAccount` хранит privileged Web identity, `ServiceManage` — Telnet/FactoryTelnet/SSH/su/vtysh fields; `system.cgi` credential-gated factory path проверяет `flag/au/ap` через OID 59 и переключает `FactoryTelnetEnable` через OID 74. Plaintext device credentials намеренно не заносятся в публичный Git/логи.
- Текущий прямой XG140 stock bootstrap target: privileged Web -> Factory Telnet -> обычный Telnet shell -> доказанный `su` в фактический UID0 -> `id -u == 0`. XG040 FTP/Samba escalation остаётся fallback, а не обязательным шагом.
- Перед первой persistent hardware write остаются blockers: убрать двойной `[y/N]` в native helper + `update_bootloader(confirm=True)`; проверить STOCK `/api/update-ursusboot` на XG040-only hardcoding и full mtd0 readback/env preservation; ужесточить persistent-identity gate перед sysupgrade; проверить XG140 stock-layout geometry и UrsusBoot Ethernet на железе.
- Статус XG140 NATIVE1: **CI PASS / PERSISTENT HW WRITE PENDING**. CI success не является hardware acceptance.

# Development checkpoint — `feature/mf-an7583` / MF2 HWTEST4 / STOCKRESTORE1 (2026-09-09)

- Добавлен слой `BoardProfile` для MD/MF и family-aware политика применимости/записи. MD остаётся reference production/HW baseline; широкие persistent writers для MF по-прежнему отключены.
- Реализован native UrsusBoot-MF MF2 RAM bring-up для Airoha AN7583. MF2 использует `ENV_IS_NOWHERE`, `bootcmd=ursusweb`, не содержит generic MTD/UBI writer commands, все Ursus persistent entry points жёстко возвращают `-EROFS`, HTTP POST в RAM-only режиме глобально отвергается.
- MF2 source/build artifact audit проверяет exact AN7583 target, byte-identical BL31, LZMA round-trip BL33, отсутствие MD identity leakage, Kconfig writer-state и generated reports.
- HWTEST4 сужает первый Ethernet acceptance до внутренних GPHY AN7583: LAN2 `gpio2 -> phy2_led0`, LAN3 `gpio3 -> phy3_led0`. LAN1/EN8811 явно не линкуется, LAN4 отложен.
- HWTEST4 FIP: 294272 байта, SHA256 `5ac6d1fad0805d4fe256fa44ac99043f4874137b39023fb1c44cf6ca105a52f6`; U-Boot SHA256 `1f4ddd95758f3621e58fa4d9c2db5d41705050686c0cb0b4e65bf4e2036c1c4e`; UART preloader остаётся 118322 байта / SHA256 `c2ac1c183b18bc34632c958dfe0bd1dfdfb607f090e39c41126956641893362f`.
- GitHub Actions run `34360701468` прошёл build, compiled-source scope checks, independent artifact audit и upload. Артефакт: `ursusboot-mf2-ram1-an7583-hwtest4`, ZIP SHA256 `48ea1830f0d8befd0f31d5bd4de9659cd1a2d089c5f3e391b4b6edd2926de162`.
- `mf_ramboot.py` теперь закрепляет exact green HWTEST4 FIP вместо предыдущего MF2 candidate.
- EXPERT пункт 6 подключён к общему MD/MF coordinator восстановления заводской Nokia. При доказанном running OpenWrt/recovery выбирается family-specific no-UART путь U-Boot -> RAM recovery-initramfs; иначе используется BootROM/XMODEM UART.
- Исправлен cross-board defect старого no-UART backend: прежний helper мог выбрать MD recovery initramfs для MF backup.
- Stock restore сохраняет Ursus transaction policy: один осмысленный `[y/N]`, отсутствие автоматического второго bootcmd/writer после неопределённого handoff, critical readback и BL2 LAST, если затронут BL2.
- Для MF `restore_nokia` является единственным profile-scoped исключением на persistent write; install/OpenWrt/bootloader/custom/recover writers MF остаются закрыты.
- Постоянный `stock-restore-qa.yml` и integration selftests проходят. Ursus restore integration имеет статус **STATIC QA PASS / HW ACCEPTANCE REQUIRED**; UART destructive backend унаследован из HW-proven MedveFlasher lineage, но сам новый coordinator ещё не объявляется HW-proven.
- Открытый recovery debt: direct network-U-Boot entry, когда production OpenWrt уже не жив, и emergency restore из совместимого donor backup с явной реконструкцией RI serial/MAC.
- Статус MF2/HWTEST4: **STATIC QA PASS / HW-TEST CANDIDATE**, не hardware proof.

# 0.2.61 PUBLIC TEST — TEST61 / SAFETYREG1

- TEST59/60 отозваны для новых аппаратных прогонов: доказан split identity между `.scmversion` и `URSUS_VERSION`, из-за которого ONE-CLICK мог запустить лишнюю повторную запись FIP после уже доказанной direct mtd0 write/readback.
- IDENTITY1: TEST61 единообразно виден в native `version`, Web/API и build metadata.
- NOAUTOFIP1: ONE-CLICK больше не обновляет уже установленный UrsusBoot автоматически; self-update остаётся только отдельной операторской операцией WebFailsafe/EXPERT.
- UBIATTACH2: при explicit FIP self-update уже прикреплённый ожидаемый UBI используется без `ubi detach`; mismatch завершается до writer.
- UPLOADRETRY1/UPLOADABORT2: reconnect grace увеличен до 75 с; новый полный transfer cycle начинается только после `[y/N]`; failure до operation POST явно фиксируется `transaction_state=NOT_STARTED`.
- SESSIONRECOVERY1: upload/validation/precheck failure без writer не блокирует следующую попытку.
- Direct stock mtd0 write всегда имеет один `[y/N]` после backup/preflight. EXPERT пункт 1 может явно пропустить полный backup для текущего запуска; live mtd0 capture остаётся.
- POSTSYSRESET1: после успешного UBI update с `keep_settings=1` предлагается optional reset OpenWrt settings.
- DIAGSTATE1: stock self-update больше не помечает успешный этап ложным `UBI_VERIFY`.
- EMERGENCYMETA1: production TEST61 FIP и аварийный BootROM alpha3 используют раздельные manifest/hash поля; обновление production target больше не может сломать валидацию аварийного payload.
- REPROZIP1: PUBLIC TEST ZIP собирается с фиксированным `SOURCE_DATE_EPOCH`; две независимые упаковки обязаны иметь одинаковый SHA256.
- ROUTE1 integration: положительный fingerprint `nokia_stock` теперь действительно запускает authenticated read-only stock probe; generic HTTP остаётся неопределённым состоянием.
- Исправлен запуск прямо из Git checkout, поиск `config/UI_TERMS.json`, GitHub-safe состав SDK и эталон payload-манифеста с TEST61. Порядок файлов в манифестах и ZIP канонизирован между Windows и Linux.
- CONFIGTRIM1 сохранён. TEST61: raw BL33 860808 B, LZMA 291160 B, FIP 503808 B, NT_FW margin 36520 B.
- Статус: source/build QA; обязательный hardware safety regression.

# 0.2.60 PUBLIC TEST — TEST60 / CONFIGTRIM1

- UrsusBoot: `0.1.0-alpha5-UBIUX1-TEST60`.
- Отключены неиспользуемые U-Boot UBIFS filesystem commands: `CONFIG_CMD_UBIFS=n`. UBI layer и все `ubi ...` операции сохранены.
- Отключён неиспользуемый PXE/extlinux boot path: `CONFIG_CMD_PXE=n`, `CONFIG_BOOTMETH_EXTLINUX=n`, `CONFIG_BOOTMETH_EXTLINUX_PXE=n`, `CONFIG_PXE_UTILS=n`.
- TFTP/WGET и UBI сохранены; нормальный boot path остаётся `bootcmd=ursusdispatch`.
- Raw BL33: 956088 → 860176 байт (-95912); LZMA: 327650 → 291237 байт (-36413).
- Запас NT_FW перед первым сертификатом: 30 → 36443 байт. FIP физически заканчивается на `0x7b800`, env начинается с `0x7c000`.
- Runtime WebFailsafe/update/reset logic не менялась относительно TEST59.
- Статус: source/build/package QA; focused HW regression требуется для CONFIGTRIM1.

# CHANGELOG — RU

## 0.2.59 PUBLIC TEST — TEST59 / UBIOPT1 / WEBREBOOT2 / UARTASCII1 / UBIHEADROOM2

- UBIOPT1: выбор сохранения/сброса настроек OpenWrt снова виден для новой UBI-операции после предыдущего COMPLETE/FAILED; backend по-прежнему получает `X-Ursus-Keep-Settings: 1/0`.
- WEBREBOOT2: `/api/reboot` разрешён после `ursus_ubi_update_complete()` наряду с migration/self-update; Web UI проверяет HTTP status и показывает reject вместо молчаливого игнорирования.
- UARTASCII1: удалены русские runtime-строки из `cmd/ursus*.c`; machine/UART log — English printable ASCII.
- UBIHEADROOM2: direct Recovery-safe update больше не требует искусственно восстановить абсолютные 16 свободных LEB, если до операции уже меньше. Политика сохраняет существующий headroom и учитывает `projected_free`; кейс `free=7, current_fit=82, candidate=76` даёт `projected_free=13` и допускается.
- FIP safety gate сохранён: TEST59 NT_FW заканчивается за 30 байт до первого certificate block; physical FIP end `0x7b800`, protected env начинается `0x7c000`.
- Build identity: `UrsusBoot 0.1.0-alpha5-UBIUX1-TEST59`, `SOURCE_DATE_EPOCH=1788864300`, `2026-09-08 10:45:00 UTC`.
- Основной аппаратный ONE-CLICK stock→UrsusBoot→OpenWrt UBI ранее пройден на TEST57/SkyHigh S35ML02G300; TEST59 требует focused regression только новых corrective paths.

# Журнал изменений
## 0.2.58 PUBLIC TEST — TEST58 / DIAGCAP2 / REBOOTWAIT1 / BUILDDATE1 / WAITUI1

- DIAGCAP2: каждая write-capable операция создаёт `work/diagnostics/<timestamp>-<operation>/` с `status-before.json`, `status-after.json`, `/api/operation-log`, Web log, безопасным console snapshot и `operation.json`; raw JSON/log/snapshot также попадают в полный `session-*.log`.
- REBOOTWAIT1: после записи UrsusBoot ONE-CLICK сам ждёт именно Recovery до 90 секунд; старый stock HTTP больше не принимается за завершившуюся новую загрузку; двойное внутреннее/внешнее ожидание убрано.
- WAITUI1: оставшееся время ожидания не может стать отрицательным.
- BUILDDATE1: TEST58 собирается с новым фиксированным release epoch, поэтому дата U-Boot/Web/API/BUILD_INFO соответствует сборке 08.09.2026, а воспроизводимость сохраняется.
- Наследуются RESETSET1, UPLOADRETRY1 и WEBTX1 из .57. Основной аппаратный ONE-CLICK stock→UrsusBoot→OpenWrt UBI на .57/TEST57 пройден на SkyHigh S35ML02G300; TEST58 требует короткого регрессионного прогона новых изменений.

# Changelog UrsusFlasher

## 0.2.57 PUBLIC TEST — TEST57 / DIAGCAP1 / UPLOADRETRY1 / RESETSET1 / WEBTX1

- UrsusBoot public-test: `0.1.0-alpha5-UBIUX1-TEST57`, база alpha5-UBIUX1 + WEBREBOOT1.
- Исправлен off-by-one в маршруте `/api/reset-openwrt-settings`; HTTP route prefixes сопоставляются по `sizeof(literal)-1`.
- API v200 расширен геометрией NAND и структурированными полями failure/transaction state; добавлен `/api/operation-log`.
- UrsusFlasher сохраняет failure diagnostic bundle и полный status snapshot.
- HTTP upload получил bounded retry/reconcile по generation/received/total, включая потерянный ACK.
- Удалён generic automatic TFTP fallback после Web-ошибки; доказанный успех записи остаётся успехом независимо от последующей ошибки UI.
- Аппаратно зафиксирован pre-U-Boot UBI scan `0x20000..0x10000000` до ~12 с; BL2UBISCAN1 оставлен отдельной performance-задачей без изменения layout в TEST57.

Статус TEST57: `HW_REGRESSION_REQUIRED`.

## 0.2.56 — alpha5-UBIUX1 / ROUTE1 / ROOTFSENV1

- Текущий постоянный UrsusBoot обновлён до `0.1.0-alpha5-UBIUX1`; Fudan/SkyHigh NAND-драйверная линия унаследована без изменений от alpha4-FUDAN1.
- В UrsusBoot Recovery разрешён `OPENWRT_STOCK_LAYOUT → OPENWRT_UBI` через тот же физический migration backend, что и `NOKIA_STOCK → OPENWRT_UBI`; BOSA/RI/FIP сохраняются, полный BL2 записывается последним.
- Web Recovery получил флаг «Сохранить настройки OpenWrt» для UBI-обновления и отдельную кнопку «Сбросить настройки OpenWrt». UART/U-Boot получил `ursussettings reset`.
- Чистый/сброшенный `rootfs_data` создаётся как MAX−16 PEB; фактический размер сохраняется в `rootfs_data_max`, чтобы обычный OpenWrt `sysupgrade` создавал overlay того же размера. Существующий пользовательский `rootfs_data` при сохранении настроек не уменьшается.
- ROUTE1: Telnet/порт 23 больше не считается доказательством Nokia STOCK. OpenWrt → SSH только после положительного подтверждения; Nokia STOCK → Web/Telnet только после положительного vendor fingerprint. Неопределённая среда останавливается без stock fallback.
- Путь `web-fit` на UBI теперь спрашивает, сохранять ли текущие настройки.

# История изменений UrsusFlasher

Документ перечисляет опубликованные изменения рабочих версий без описания незавершённых разработческих задач.

## 0.2.55 — STATEUI8 / DIAGAUTH1 / BACKUPRAW1

- Пункты 7, 10 и 11 при неполной фоновой диагностике могут выполнить интерактивную read-only проверку root SSH: пароль запрашивает системный OpenSSH, UrsusFlasher его не сохраняет и временный ключ на роутер не устанавливается.
- Пункт 7 больше не вызывает унаследованный глобальный `verify_kit()` и не требует отсутствующие `transition-bundle.bin`/MedveFlasher payloads.
- Для пункта 7 возвращены только три точно закреплённых RAM-компонента MD: общий preloader, RC18 RECOVERY_SAFE FIP и recovery initramfs; каждый проверяется по размеру и SHA256 до UART/XMODEM.
- Для OpenWrt UBI точная резервная копия создаётся как полный физический 256-МиБ `mtd0_all_flash.bin.gz` через BootROM → RAM → read-only `/dev/mtd0` → TFTP, с повторным чтением каждого блока и итоговым SHA256.
- Для UBI дополнительно формируются `mtd1_bl2.bin.gz`, `mtd2_ubi.bin.gz`, `RAW_BACKUP.json` и `SHA256SUMS.txt`; пункт 8 умеет проверять этот формат.
- Старый stock-backup `mtd0..mtd16` сохранён для Nokia STOCK. FUDAN1 и комплектные OpenWrt-образы не изменены.

## 0.2.54 — STATEUI7 / MENUOPS1

- Пункты установки и обновления UrsusBoot объединены в пункт 2 «Установить или обновить UrsusBoot»; прежний пункт 4 скрыт и остаётся совместимым псевдонимом пункта 2.
- Под каждым пунктом EXPERT добавлена короткая строка, объясняющая действие и используемый транспорт.
- Пункт 3 доступен из установленной OpenWrt: образ передаётся по SSH, проверяется штатным `sysupgrade -T` и записывается через `sysupgrade -v -n`; `-F` не используется.
- Из UrsusBoot Recovery пункт 3 продолжает использовать HTTP API Recovery.
- Для передачи пользовательского sysupgrade добавлен бинарный SSH-stream без зависимости от `scp`, `sftp` или `base64` на роутере.
- FUDAN1 и комплектные образы OpenWrt не изменены.

## 0.2.53 — ERRORUI1 / SSHBIN1

- При ошибке EXPERT и ONE-CLICK теперь показывают короткую строку `[ПРИЧИНА] ...` непосредственно в интерфейсе; полный объект исключения по-прежнему сохраняется в журнале сеанса.
- Установка UrsusBoot из OpenWrt больше не требует утилиту `base64` на роутере для чтения `fip`/boot block. Бинарное обратное чтение выполняется напрямую через stdout системного OpenSSH, а stderr остаётся отдельным каналом.
- Исправлен обнаруженный на китайской OpenWrt отказ `ash: line 0: base64: not found` до начала записи FIP.
- FUDAN1 и образы OpenWrt не изменены.
## 0.2.52 — STATEUI6 / ACTIONPREFLIGHT1

- Пассивный `DeviceState` больше не является глобальным запретом для операций записи.
- Пункты 1, 2 и 5 остаются доступными при неполной фоновой диагностике; окончательное разрешение выполняет preflight самой операции.
- Для OpenWrt пароль SSH запрашивается при выборе операции, если автоматическая проверка без пароля не смогла подтвердить root.
- Блок состояния устройства удалён из шапки EXPERT и перенесён в информационный пункт 10.
- Из заголовка EXPERT удалено описание изменений сборки; оно остаётся в changelog.
- Исправлено чтение UTF-8 в `selftest_rootfsmax2.py` на русской Windows.
- Репозиторий сделан устойчивым к Windows `core.autocrlf`: текстовые файлы нормализуются в LF, `.cmd` — в CRLF; воспроизводимые `.log` явно не игнорируются.
- Унаследованный USB-backup agent больше не считается обязательной частью текущего комплекта; поддерживаемые пути резервного копирования — TFTP и BootROM/RAM.

## 0.2.51 — STATEUI5

- Уточнена русская терминология пользовательского интерфейса.
- Пункт 2 переименован в «Установить или переустановить загрузчик».
- Пункт 3: «Записать пользовательскую прошивку OpenWrt».
- Пункт 6: «Восстановить заводскую прошивку Nokia».
- Пункт 7: «Создать полную копию flash-памяти».
- Пункт 10: «Доступные операции для устройства».
- Сетевая подсказка использует формулировку «рекомендуется использовать порты LAN2 или LAN3».
- Прошивочные образы и механизмы записи не изменены относительно 0.2.50.

## 0.2.50 — STATEUI4

- В `DeviceState` добавлено отдельное состояние среды выполнения OpenWrt: `PERSISTENT_ROOT`, `RAM_ROOT`, `UNKNOWN`.
- Среда определяется по фактической топологии корневой файловой системы.
- Пункт 2 показывает конкретный способ установки загрузчика: Telnet из Nokia STOCK, SSH из установленной OpenWrt или SSH из OpenWrt, запущенной в RAM.
- Пункт 10 отображает распознанную среду выполнения.

## 0.2.49 — PAYLOADREFRESH1

- Два рабочих образа OpenWrt для Nokia XG-040G-MD заменены на сборку UnameOne от 06.09.2026.
- OpenWrt: `r36009+75-6c315233aa`, Linux 6.18.44.
- Добавлена рекомендация использовать LAN2/LAN3.
- LAN4 сохранён в конфигурации автора сборки и после загрузки OpenWrt работает как WAN.
- Служебные initramfs UrsusFlasher не заменялись.

## 0.2.48 — STATEUI3

- `human()` прекращает работу на неизвестном машинном значении вместо тихой подстановки `UNKNOWN`.
- Добавлена автоматическая проверка полного покрытия UI-переводами.
- Исправлены подписи `TCBOOT`, `FOUND` и `CLEAN`.

## 0.2.47 — STATEUI2

- `probe_status` сделан монотонным в пределах одного опроса: `COMPLETE -> PARTIAL -> FAILED`.
- Значения `DeviceState` и причины опроса переводятся только на границе пользовательского интерфейса.
- Для доступных пунктов информационная подсказка отделена от причины блокировки.

## 0.2.46 — STATEUI1

- Добавлен единый read-only `DeviceState` для EXPERT и проверки применимости операций.
- Добавлена полная резервная копия flash-памяти в режиме чтения.
- Добавлен устойчивый к прерыванию журнал операций на стороне ПК.
- EXPERT переведён на стабильное меню 1–12.

## 0.2.45 — FUDAN1 / SSH1

- UrsusBoot FUDAN1 получил поддержку Fudan FM25G01B и FM25G02B.
- Добавлена установка/переустановка UrsusBoot из OpenWrt по root SSH.
- При наличии UBI-тома `fip` обновляется именно этот том.
- Для физического boot block используется отдельный AArch64 helper `ursus-mtd-raw` и обязательное полное обратное чтение.

## 0.2.44–0.2.41

- Уточнён пользовательский интерфейс UrsusBoot и диагностические подписи.
- Реализовано увеличение `rootfs_data` после свежего перехода STOCK -> UBI.
- Прямая установка UrsusBoot из Nokia STOCK переведена на запись подготовленного `mtd0` с сохранением ROM prefix и tcboot env.
- Сохранена обязательная полная резервная копия перед первой записью NAND.

## Ранние версии

Ранние выпуски сформировали текущую аварийную BootROM/UART-инфраструктуру, раздельную диагностику и восстановление, проверку загрузочных объектов после записи, русскую консоль и единые launchers ONE-CLICK/EXPERT.