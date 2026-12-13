# ADR 1: Modul monolit arxitekturası

## Status

Qəbul edilib

## Kontekst

Layihə 7 həftə ərzində 3-4 nəfərlik komanda ilə yazılır. Komandanın təcrübəsi azdır və hər üzv koddakı hər sətri izah edə bilməlidir.

## Qərar

Layihə modul monolit kimi yazılır: bir proqram, amma daxilində ayrı modullar var (məsələn: sifarişlər, kuryerlər, çatdırılma statusları). Hər modulun başqa modulların istifadə edə biləcəyi açıq interfeysi olur. Mikroservis istifadə edilmir.

## Nəticələr

- Üstünlük: bir proqram və bir Docker qutusu olduğu üçün quraşdırma və test sadədir.
- Üstünlük: modullar ayrıdır, ona görə komanda üzvləri paralel işləyə bilər.
- Mənfi: bütün modullar birlikdə işə düşür. Proqram çox böyüsə, bölmək çətinləşə bilər.