# User story-lər

Sifarişin statusları: yaradılıb, kuryerə təyin edilib, yolda, çatdırılıb, ləğv edilib.

## US-1: Sifariş yaratmaq

Operator kimi sifariş yaratmaq istəyirəm ki, çatdırılma prosesi başlasın.

Qəbul meyarları:
- Sifariş ünvan və qəbul edənin adı ilə yaradılır.
- Yeni sifarişin statusu "yaradılıb" olur.
- Ünvan boşdursa, sifariş yaradılmır və xəta qaytarılır.

## US-2: Sifarişlərə baxmaq

Operator kimi sifarişlərin siyahısına baxmaq istəyirəm ki, hansının hansı vəziyyətdə olduğunu bilim.

Qəbul meyarları:
- Bütün sifarişlər siyahıda görünür.
- Siyahını status üzrə süzmək olur.

## US-3: Kuryer əlavə etmək

Operator kimi yeni kuryer əlavə etmək istəyirəm ki, ona sifariş verə bilim.

Qəbul meyarları:
- Kuryer adı ilə yaradılır.
- Adı boş olan kuryer yaradılmır.

## US-4: Kuryeri sifarişə təyin etmək

Operator kimi sifarişi kuryerə vermək istəyirəm ki, çatdırılma üçün məsul adam bilinsin.

Qəbul meyarları:
- Təyin edəndə sifarişin statusu "kuryerə təyin edilib" olur.
- Mövcud olmayan kuryer təyin edilə bilməz.

## US-5: Sifarişi yola salmaq

Kuryer kimi sifarişi götürdüyümü qeyd etmək istəyirəm ki, sifariş "yolda" görünsün.

Qəbul meyarları:
- Yalnız "kuryerə təyin edilib" statusunda olan sifariş "yolda" statusuna keçə bilər.

## US-6: Sifarişi çatdırmaq

Kuryer kimi sifarişin çatdırıldığını qeyd etmək istəyirəm ki, proses bitsin.

Qəbul meyarları:
- Yalnız "yolda" olan sifariş "çatdırılıb" statusuna keçə bilər.
- Çatdırılmış sifarişin statusu bir daha dəyişmir.

## US-7: Sifarişi ləğv etmək

Operator kimi sifarişi ləğv etmək istəyirəm ki, lazım olmayan sifariş çatdırılmasın.

Qəbul meyarları:
- Yalnız "yaradılıb" və ya "kuryerə təyin edilib" statusunda olan sifariş ləğv edilə bilər.
- "Yolda" və "çatdırılıb" sifarişləri ləğv etmək olmaz.

## US-8: Status tarixçəsinə baxmaq

Operator kimi sifarişin status tarixçəsinə baxmaq istəyirəm ki, nə vaxt nə baş verdiyini bilim.

Qəbul meyarları:
- Hər status dəyişikliyi vaxtı ilə qeyd olunur.
- Tarixçədə dəyişikliklər xronoloji sıradadır.

## Çətin hissə: status keçidləri

İcazəli keçidlər:
- yaradılıb → kuryerə təyin edilib
- yaradılıb → ləğv edilib
- kuryerə təyin edilib → yolda
- kuryerə təyin edilib → ləğv edilib
- yolda → çatdırılıb

Son statuslar "çatdırılıb" və "ləğv edilib" sonrakı dəyişikliyə icazə vermir.

### Ssenari 1: Çatdırılmış sifariş yenidən yola çıxa bilməz

- Given: sifarişin statusu "çatdırılıb"-dır
- When: onu "yolda" statusuna keçirməyə çalışılır
- Then: keçid rədd edilir, xəta qaytarılır və status "çatdırılıb" qalır

### Ssenari 2: Kuryersiz sifariş yola çıxa bilməz

- Given: sifarişin statusu "yaradılıb"-dır
- When: onu "yolda" statusuna keçirməyə çalışılır
- Then: keçid rədd edilir və status "yaradılıb" qalır

### Ssenari 3: Təyin edilmiş sifariş yola çıxa bilər

- Given: sifarişin statusu "kuryerə təyin edilib"-dir
- When: onu "yolda" statusuna keçirirlər
- Then: keçid qəbul edilir və status "yolda" olur

### Ssenari 4: Yoldakı sifariş çatdırıla bilər

- Given: sifarişin statusu "yolda"-dır
- When: onu "çatdırılıb" statusuna keçirirlər
- Then: keçid qəbul edilir və status "çatdırılıb" olur

### Ssenari 5: Ləğv edilmiş sifariş dəyişdirilə bilməz

- Given: sifarişin statusu "ləğv edilib"-dir
- When: istənilən başqa statusa keçirməyə çalışılır
- Then: keçid rədd edilir və status "ləğv edilib" qalır

### Ssenari 6: Yoldakı sifariş ləğv edilə bilməz

- Given: sifarişin statusu "yolda"-dır
- When: onu ləğv etməyə çalışılır
- Then: keçid rədd edilir və status "yolda" qalır