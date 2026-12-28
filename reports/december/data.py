from datetime import datetime, timedelta
# (order, utc, total, shipping, discount_from_codes, full_price_value_of_goods, lines)
O = [
("nck1468","2026-12-02T08:55",200645,4000,0,196645,"Zipper Top, Black + MMVI Shirt, White"),
("nck1469","2026-12-05T10:38",349300,0,0,349300,"Farrko Barrel Pant, Red + Farrko Afro Dress, Nude"),
("nck1470","2026-12-08T16:44",179000,4000,0,175000,"Farrko Barrel Pant, Pink"),
("nck1471","2026-12-08T20:43",383960,0,0,383960,"4 LXN Jerseys S2, Green"),
("nck1472","2026-12-12T09:20",99990,4000,0,95990,"LXN Jersey S2, Green"),
("nck1473","2026-12-13T08:12",126000,15000,0,111000,"Supaman Tee, White"),
("nck1474","2026-12-14T16:09",99990,4000,0,95990,"LXN Jersey S2, Green"),
("nck1475","2026-12-14T21:07",105600,15000,0,90600,"NACK Art Silk Pant, Black"),
("nck1476","2026-12-16T15:42",145950,4000,0,167000,"Pangolin Tee, Black"),
("nck1477","2026-12-16T18:18",164310,4000,0,188600,"NACK Man ID 2pcs 2.0 (Chuks)"),
("nck1478","2026-12-16T18:35",290434,4000,0,336980,"2 LXN Jerseys S2 + Royal Artefacts Tee"),
("nck1479","2026-12-17T14:06",195980,4000,50000,241980,"2 LXN Jerseys S2 + 2 free name prints"),
("nck1480","2026-12-17T16:36",383960,0,0,383960,"4 LXN Jerseys S2, Green"),
("nck1481","2026-12-19T15:09",148155,0,0,174300,"Farrko Afro Dress, Nude"),
("nck1482","2026-12-19T20:59",95200,0,0,112000,"Ndokazi Dress, Red"),
("nck1483","2026-12-23T10:31",258590,0,0,258590,"NOK Stripe Shirt + Palazart Pant (Ife)"),
("nck1484","2026-12-23T11:02",116950,4000,0,112950,"NothLove Dress 3.0, Green"),
("nck1485","2026-12-23T12:12",110990,15000,0,95990,"LXN Jersey S2, White"),
("nck1486","2026-12-24T07:23",76950,4000,0,72950,"Northlove Dress 2.0, Orange"),
("nck1487","2026-12-24T12:43",209100,0,36900,246000,"Supaman Tee + Bamako Top, Green"),
("nck1488","2026-12-24T12:45",81591.5,0,14398.5,95990,"LXN Jersey S2, White"),
("nck1489","2026-12-24T13:38",326366,0,57594,383960,"4 LXN Jerseys S2"),
("nck1490","2026-12-25T15:32",161500,4000,0,157500,"Tribe Man 2pcs, Sky Blue"),
("nck1491","2026-12-26T10:50",168792,0,0,210990,"LXN Jersey S2 + NACK Moon Zip Tee"),
("nck1492","2026-12-26T13:21",144000,4000,0,175000,"Farrko Barrel Pant, Black"),
("nck1493","2026-12-26T13:54",24000,4000,0,25000,"Name printing (customisation)"),
("nck1494","2026-12-26T14:15",176800,0,0,221000,"Farrko Alase 2pcs, Nude"),
("nck1495","2026-12-26T15:17",159776,0,0,199720,"NACK Man ID 2pcs 2.0 (Ife)"),
("nck1496","2026-12-26T18:00",76792,0,0,95990,"LXN Jersey S2, Green"),
("nck1497","2026-12-26T18:06",76792,0,0,95990,"LXN Jersey S2, Green"),
("nck1498","2026-12-26T18:36",206000,0,0,257500,"Nubian 2pcs + NACK Culture Cap"),
("nck1499","2026-12-27T13:59",64400,4000,0,60400,"LXN Jersey, Black"),
("nck1500","2026-12-28T07:18",106000,0,0,106000,"ONA Pant, Grey"),
]
PIECES = {"nck1471":4,"nck1478":3,"nck1479":2,"nck1480":4,"nck1489":4,"nck1468":2,"nck1469":2,"nck1483":2,"nck1487":2,"nck1491":2,"nck1498":2,"nck1493":0}
def lagos(t): return datetime.fromisoformat(t)+timedelta(hours=1)
orders=[]
for n,t,tot,sh,dc,full,desc in O:
    d=lagos(t); orders.append(dict(n=n,dt=d,day=d.day,total=tot,ship=sh,goods=tot-sh,full=full,disc=full-(tot-sh),desc=desc,pieces=PIECES.get(n,1)))
DAYS=[ # day#, date, offer, email key
(1,15,"First 20 orders get a free gift"),
(2,16,"15% off sitewide"),
(3,17,"Free name printing on 2+ LXN jerseys"),
(4,18,"Classic Sweat Top 50% off"),
(5,19,"15% off NACK Her"),
(6,20,"Free delivery over ₦150K"),
(7,21,"10% off orders ₦300K+"),
("7+",22,"Day 7 extended: 10% off ₦300K+"),
(8,23,"Free name on LXN jerseys"),
(10,24,"15% off NACK Him"),
(11,25,"Christmas: 2 LXN jerseys + free scarf"),
(12,26,"20% off everything"),
]
# email stats: recipients, delivered, opens, open rate, clicks, click rate, orders, revenue, unsub, note
EM={
15:("Day 1: 12 Days starts",2609,2578,808,.31342,13,.00504,1,145950,5,""),
16:("Day 2: 15% off sitewide",2605,2575,775,.30097,11,.00427,1,290434,4,""),
17:("Day 3: LXN free names",2596,2571,768,.29872,16,.00622,1,148155,4,""),
18:None,
19:("Day 5: 15% off NACK Her",2592,2566,748,.2915,9,.00351,1,95200,3,""),
20:("Day 6: free delivery",2585,2561,765,.29871,13,.00508,0,0,4,""),
21:("Day 7: 10% off ₦300K+",2603,0,0,0,0,0,0,0,0,"skipped"),
22:("Day 7 extended",2576,2557,725,.28354,6,.00235,0,0,1,""),
23:("Day 8: free name on LXN",2573,2555,702,.27476,8,.00313,1,258590,1,""),
24:("Day 10: 15% off NACK Him",2565,2554,687,.26899,4,.00157,0,0,2,""),
25:("Day 11: Christmas scarf",2562,2547,656,.25756,7,.00275,0,0,0,""),
26:("Day 12: 20% off everything",2562,2547,607,.23832,6,.00236,2,282792,2,""),
}
LASTCALL=("Day 12: Last call",2584,0,0,0,0,0,0,0,0,"skipped")
