# ABM: civil registration books, Sergio (Fernandes) line

1 January 2027. Catalogue API only, 6 seconds apart. No scan read, nothing requested. No family link changes.

## Which books are online (Ponta do Sol)

Found by searching book titles. "Online" means the book record is flagged as having published files.

| Series | Books seen from 1929 on | What it means |
|---|---|---|
| Births (`PT/ABM/CRCPTS/001`) | none (13 earlier books returned) | The 1938 birth of José Fernandes Garcês and of Júlio Vieira Chá-Chá, and the 1943 birth of Fernanda Fernandes Pita, cannot be read online from this series |
| Marriages (`PT/ABM/CRCPTS/002`) | every year 1929-1970, all flagged online: [1929](https://arquivo-abm.madeira.gov.pt/descriptions/62641) to [1970](https://arquivo-abm.madeira.gov.pt/descriptions/1081475) | A marriage whose item record shows no file can be read in its year's book, as earlier reports did |
| Death extracts | every year 1929-1958, all flagged online: [1929](https://arquivo-abm.madeira.gov.pt/descriptions/63306) to [1958](https://arquivo-abm.madeira.gov.pt/descriptions/63288) | Already noted in [civil deaths after 1911](../sergio-luisana/round3/civil-deaths-after-1911.md) |

## Already covered

The line's marriages of 1930, 1936, 1940, 1947, 1961 and 1966, and the 1911-1915 births, were read in earlier reports (`../sergio-luisana/`).

## One open route (not searched)

Ana Pita and António Fernandes (married 1874) have Probable parents. If either died in the municipality after 1911, the death extract should name both parents. This is an inference from the marriage date. The books have only handwritten first-name indexes, so it means reading them year by year.

## Search note

The working query is `/api/descriptions/search?filter.*.ContainsAllWords=...&page=1&perPage=250`. `searchString=` is ignored and returns the whole catalogue.
