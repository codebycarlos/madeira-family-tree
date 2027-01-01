# ABM: notarial books and estate files, Alfredo's line

1 January 2027. Catalogue descriptions only, through the ABM API, at least 5 seconds apart. No scan was read. Record links are `https://arquivo-abm.madeira.gov.pt/descriptions/ID`.

## Notarial books

- The catalogue has three notary offices: Calheta ([2956382](https://arquivo-abm.madeira.gov.pt/descriptions/2956382)), Machico ([2956384](https://arquivo-abm.madeira.gov.pt/descriptions/2956384)) and Santana ([2956381](https://arquivo-abm.madeira.gov.pt/descriptions/2956381)). None has child entries online.
- All three point to the finding aid *Inventário de Registos Notariais* (2024, idd 55 and 55-A): [IDD_55_e_55_A_NOT.pdf](https://arquivo-abm.madeira.gov.pt/api/media?filename=IDD_55_e_55_A_NOT.pdf). It is also in the reading room, floor 2. **Carlos can download it** and look for the Ponta do Sol and Canhas notaries.
- No Ponta do Sol notary office or book was found by title ("cartório notarial", "notarial Ponta do Sol", "notas Ponta do Sol", "tabelião Ponta do Sol", "notário").
- Deeds by Ponta do Sol notaries survive as copies inside chapel and court files (for example [2631687](https://arquivo-abm.madeira.gov.pt/descriptions/2631687), already read in earlier reports).

## Estate inventories (court files, not notarial)

These IDs were not found in earlier reports or the tree. Each is a lead only: a matching name does not show it is our person.

| ID | Year | Parish | Parties |
|---|---|---|---|
| [1201275](https://arquivo-abm.madeira.gov.pt/descriptions/1201275) | 1910-13 | Ponta do Sol | António Vieira Alves and wife Justina do Espírito Santo |
| [1270885](https://arquivo-abm.madeira.gov.pt/descriptions/1270885) | 1914 | Ponta do Sol | Antónia Vieira Alves, widow of João da Silva Serrado |
| [1248537](https://arquivo-abm.madeira.gov.pt/descriptions/1248537) | 1921 | Ponta do Sol | Antónia da Silva do Serrado and husband António Vieira Alves |
| [1281429](https://arquivo-abm.madeira.gov.pt/descriptions/1281429) | 1935 | Ponta do Sol | António Vieira Alves and wife Antónia da Silva de Jesus |
| [1287456](https://arquivo-abm.madeira.gov.pt/descriptions/1287456) | 1906 | Ponta do Sol | Andresa de Jesus, widow of Manuel Vieira Alves |
| [1322044](https://arquivo-abm.madeira.gov.pt/descriptions/1322044) | 1927 | Ponta do Sol | Ana Gomes or Ana Vieira Alves; João da Silva da Vargem |
| [1222190](https://arquivo-abm.madeira.gov.pt/descriptions/1222190) | 1934 | Ponta do Sol | Agostinha Vieira Alves and husband Teodoro Rodrigues Perdigão |
| [1254034](https://arquivo-abm.madeira.gov.pt/descriptions/1254034) | 1915 | Canhas | Helena de Jesus and husband Manuel Vieira Alves |
| [1210180](https://arquivo-abm.madeira.gov.pt/descriptions/1210180) | 1932 | Canhas | José Vieira Alves (title cut off) and others |

[1250366](https://arquivo-abm.madeira.gov.pt/descriptions/1250366) (Agostinho Vieira Alves, 1904-06) was already known. Its description says his first wife was Teodora da Silva and that it is attached to the inventory of Ana Gomes de Jesus.

## Limits

- "Vieira Alves" in descriptions returns 805 hits; the search fetched at most 1,200 per query and screened them by script, dropping parish, civil and passport entries.
