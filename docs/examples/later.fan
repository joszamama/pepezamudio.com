from datetime import date, timedelta

def age(born, travel):
    b = date.fromisoformat(str(born))
    d = date.fromisoformat(str(travel))
    return d.year - b.year - ((d.month, d.day) < (b.month, b.day))

def turns_twelve(born):
    b = date.fromisoformat(str(born))
    return b.replace(year=b.year + 12)

def day(travel):
    return date.fromisoformat(str(travel))

<start> ::= <born> "," <outbound> "," <inbound>
<born> ::= "2014-" <month> "-" <dom>
<outbound> ::= "2026-" <month> "-" <dom>
<inbound> ::= "2026-" <month> "-" <dom>
<month> ::= "01" | "02" | "03" | "04" | "05" | "06" | "07" | "08" | "09" | "10" | "11" | "12"
<dom> ::= '0' <nonzero> | '1' <digit> | '2' <small>
<nonzero> ::= '1' | '2' | '3' | '4' | '5' | '6' | '7' | '8' | '9'
<digit> ::= '0' | <nonzero>
<small> ::= '0' | '1' | '2' | '3' | '4' | '5' | '6' | '7' | '8'

where day(<outbound>) < day(<inbound>)
where age(<born>, <outbound>) == 11
where turns_twelve(<born>) == day(<inbound>) + timedelta(days=1)
