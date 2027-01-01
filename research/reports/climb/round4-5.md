# Round 4, share 5

Run on 31 December 2026. Share: every 32nd person with an unknown parent, starting at index 4, sorted by id (334 people, 11 picked): agueda-fernandes-parent-m1614, antonio-goncalves-parent-m1619, catarina-fernandes-m1665, francisco-alvares-parent-m1579, inacio-de-gouveia-parent-m1701, joao-da-silva-parent-m1785, manuel-da-silva-parent-m1730, manuel-rodrigues-parent-m1659, maria-fernandes-parent-m1612, maria-rodrigues-grandparent-m1738, sebastiao-fernandes-m1599.

Result: no new parent link. Nothing in people/ was edited. Archive requests were at one per 2.2 seconds, with no errors. Record links are https://arquivo-abm.madeira.gov.pt/descriptions/ID.

## Found, not strong enough to link

| Person | Finding | Grade |
|---|---|---|
| maria-rodrigues-grandparent-m1738 / gaspar-nunes-grandparent-m1738 | Their grandson is Francisco **Nunes da Costa**. The Arco da Calheta marriage index has [98722](https://arquivo-abm.madeira.gov.pt/descriptions/98722), 1662, Gaspar Nunes da Costa x Maria Gonçalves (book 2, a copy; no scan served). The wife is Maria Gonçalves, not Maria Rodrigues, so it may be a first or second marriage of the same man or another man. The 1757 Gaspar Nunes da Costa ([263416](https://arquivo-abm.madeira.gov.pt/descriptions/263416), Estreito) is too late. | Lead only. Not a link |
| maria-da-ascensao-parent-m1738 (daughter of the above, wife of Manuel Rodrigues) | Estreito da Calheta marriage [178423](https://arquivo-abm.madeira.gov.pt/descriptions/178423), 1711, Manuel Rodrigues x Maria da Ascensão, Liv. 1062 f. 18v. Date fits a son who was a widower marrying in 1738. The API lists a scan but `/digitalobjects` returns nothing, so the entry could not be read, and the entry text is empty. Other Manuel Rodrigues x Maria da Ascensão: [149130](https://arquivo-abm.madeira.gov.pt/descriptions/149130) (1673, too early), [315580](https://arquivo-abm.madeira.gov.pt/descriptions/315580) (1717, Clara Maria da Ascensão, not her), [630091](https://arquivo-abm.madeira.gov.pt/descriptions/630091) (1681, Santana). | Possible for the marriage. Unread |
| inacio-de-gouveia-parent-m1701 | Scan saved for 169711 (1709, Inácio de Gouveia x Isabel Vieira) is file 0079.jpg and shows the wrong page, as the README warns for Canhas 1693 to 1743. The bottom entry (5 May 1709, margin "Ignacio ... Maria Vieira") names the groom's parents in a hand too faint to read at this size; I read nothing and claim nothing. | Unread |

## Searched, nothing

| Person | Search | Result |
|---|---|---|
| francisco-alvares-parent-m1579 | records.db "Francisco Alvares" + "Margarida Lopes"; archive title search in all series; also "Margarida Lopes" alone | No hit. No report before this one mentions him |
| agueda-fernandes-parent-m1614 | Archive title search "João Gomes" + "Águeda Fernandes", level D | 0 hits. Round 2 also found none |
| antonio-goncalves-parent-m1619 | Archive title "António Gonçalves" + "Helena Gomes"; records.db "Helena Gomes" | No marriage entry |
| sebastiao-fernandes-m1599 | Archive title "Sebastião Fernandes Sardinha" | Only Sebastião Sardinha x Ana Fernandes ([126731](https://arquivo-abm.madeira.gov.pt/descriptions/126731), Madalena do Mar 1637) and x Luzia Fernandes ([224973](https://arquivo-abm.madeira.gov.pt/descriptions/224973), 1651). Both too late for a man who was a widower in 1599. Not taken |
| manuel-da-silva-parent-m1730 | records.db "Manuel da Silva" + "Maria Gonçalves": 43 hits | The two rivals ([169510](https://arquivo-abm.madeira.gov.pt/descriptions/169510), 1693, and [169700](https://arquivo-abm.madeira.gov.pt/descriptions/169700), 1707) are the ones round 3 knew. Later entries 169985 (1732) and 170011 (1733) are after the 1730 marriage. Baptism book 31555 has no scans served through the API (0 files), so it cannot be paged |
| joao-da-silva-parent-m1785 | Checked saved scans: `research/scans/42296` and `31555` are empty | Baptism books 42296 and 48627 still need page-by-page reading. Only 48627 images 340 to 527 are saved |
| manuel-rodrigues-parent-m1659 | Reread 198991 notes in earlier reports | Father already named dead and "of the Sé". No parents' names to climb with. A Sé baptism before 1640 is the only route, and common names make it unsafe |
| maria-fernandes-parent-m1612 | Earlier reports | The Enes husband's first name is still unread. Nothing new |
| catarina-fernandes-m1665 | Earlier reports | 170286 has heavy bleed-through. Nothing new |

## Dead ends

- Arco da Calheta marriage books are online ([1912](https://arquivo-abm.madeira.gov.pt/descriptions/1912) 1642 to 1693, [48247](https://arquivo-abm.madeira.gov.pt/descriptions/48247) 1704 to 1743), but the catalogue has no entry for Gaspar Nunes x Maria Rodrigues, so the couple married either before 1642 or in a book not indexed by name. Book 2 is a copy and is the next page-by-page target.
- Estreito da Calheta book 3 (2026, 1706 to 1740) and its entries serve no images through the API, although `HasDigitalRepresentation` is true.
- Free-text search in the API is still ignored. Only the filter parameters work.

## Next steps

1. Page Arco da Calheta marriage book 2 (ID 1912) and the baptism books for Gaspar Nunes with Maria Rodrigues or Maria Gonçalves.
2. Check whether the 1662 Gaspar Nunes da Costa has a first or second marriage.
3. Read the 1709 entry for Inácio de Gouveia on the right Canhas page, which is not 0079.jpg.
