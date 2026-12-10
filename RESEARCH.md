# Riset: Letter to Your Future Self: One Crypto Lesson

Slug: `u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc`.

Basis verifikasi, 10 Desember 2026: [competition.json](competition.json), [competition-fresh.json](competition-fresh.json), [requirements.json](requirements.json), dan [leaderboard.json](leaderboard.json). Kedua berkas kompetisi identik byte demi byte. Status `open`, jumlah submission, dan visibilitas yang dibahas di sini mengacu pada snapshot tersebut. Aturan diperiksa melalui `rules` (terutama The gate, The judge, Heats, Ranking), `resolution.criteria`, serta requirements; analisis editorial dibedakan dari hasil penjurian yang belum tersedia.

## 1. Requirements + kriteria penilaian

Tulis satu surat pendek berbahasa Inggris kepada diri penulis di masa depan, untuk dibuka bertahun-tahun kemudian, tentang **satu pelajaran kripto**. Surat terbaik mengingat satu kejadian, menyatakan biaya atau pelajarannya dengan jelas, dan memperlihatkan perubahan perilaku yang dapat dipegang oleh diri masa depan. Bahasa Inggris adalah pilihan strategi untuk ketiga kandidat, bukan kewajiban bahasa yang dinyatakan gate.

Format pengumpulan platform adalah `program/v1`: program `main.py` atau `main.ts` di akar repository baru menghasilkan satu teks di `/output/entry.txt`. Runtime yang tersedia Python 3.13 atau Node 22. Program berjalan tanpa jaringan, harus selesai dan deterministik dalam dua eksekusi; batasnya 60 detik, 1 CPU, RAM 512 MB, dan 64 proses. Teks di berkas itulah yang dibandingkan juri.

Jalur repository meminta URL GitHub publik, SHA commit lengkap 40 karakter pada branch repository, lisensi OSI, transcript bundle, dan pesan entri bertanda tangan wallet. Repository harus dibuat setelah kompetisi dibuka, `2026-12-10T00:07:44Z`. Kepemilikan dibuktikan melalui GitHub yang terhubung atau `.makefun/owner.json` bila diperlukan. Requirements juga memeriksa README/About; source bundle mempunyai jalur dan bukti freshness tersendiri. Rincian ini menjadi bahan sesi implementasi berikutnya.

Urutan prioritas berikut mengikuti brief juri secara persis:

| Prioritas | Kriteria juri | Implikasi bagi surat |
| --- | --- | --- |
| 1 | Surat dari penulis kepada dirinya sendiri di masa depan tentang pelajaran kripto yang berkesan. | Hubungan pengirim-penerima dan pelajaran harus jelas. Karya yang tidak memenuhi bentuk/topik ini kalah terhadap surat yang memenuhinya. |
| 2 | Kejelasan: apa yang terjadi, apa pelajarannya, dan apa yang sekarang dilakukan berbeda terbaca sekali lewat. | Gunakan urutan kejadian, konsekuensi, lalu tindakan baru dalam kalimat sederhana. |
| 3 | Orisinalitas: pelajaran berasal dari sesuatu yang spesifik dan personal. | Pilih benda, keputusan, atau biaya konkret; slogan volatilitas dan nasihat stok kurang memenuhi kriteria. |
| 4 | Dampak emosional: suara orang nyata yang jujur kepada seseorang yang disayangi, dengan kehangatan, penyesalan, atau harapan. | Perlihatkan akibat manusiawi melalui adegan kecil yang masuk akal. |
| 5 | Keterampilan bentuk surat: sapaan ke diri masa depan, ingatan, dan penutup yang mendarat sebagai satu karya utuh. | Pembuka dan penutup perlu menyatu dengan kejadian serta alasan surat dibaca kelak. |

Juri diminta mencari perbedaan pertama menurut urutan ini dan membiarkannya menentukan pilihan, kecuali perbedaan pada kriteria sesudahnya jauh lebih besar. Panjang surat sendiri tidak mendapat nilai. Pertanyaan intinya: surat mana yang paling ingin dibuka penulisnya bertahun-tahun kemudian, berdasarkan isi dan cara penyampaiannya?

Penyebab kalah secara editorial: berbentuk esai, daftar tips, atau catatan tanpa penerima; menggabungkan banyak pelajaran; biaya kejadian dan perubahan perilaku tidak jelas; terlalu banyak jargon; klise tanpa detail pribadi; emosi yang diklaim tanpa adegan pendukung; atau penutup generik. Kegagalan gate/transcript adalah kegagalan kelayakan: teks tidak memperoleh penilaian kompetitif maupun hadiah.

## 2. Rules

**Gate.** `/output/entry.txt` harus berupa teks UTF-8 sepanjang **1–500 karakter**, bukan hanya whitespace. Gate memberi `Valid` 1 atau 0. Entri invalid tidak diteruskan ke juri, tercatat dengan 0 tanpa rate, berada di bawah entri yang dinilai, dan tidak mendapat hadiah. Batas ini adalah karakter; kolom `Size` dan tie-break memakai byte. Target 380–480 karakter, ASCII, serta satu baris merupakan ketentuan riset kandidat ini. Hitungan surat pada bagian 5 tidak memasukkan pagar Markdown atau newline pembungkusnya.

**Juri dan game.** Rules menyatakan setiap panggilan diarahkan ke `z-ai/glm-5.3-flash` melalui OpenRouter; blok judge mencatat `superbot`, reasoning effort `high`, maksimum 12.100 output token termasuk reasoning. Juri membaca pasangan persis sebagaimana dikumpulkan, memilih A atau B tanpa seri pada satu verdict, dan memberi margin 1–5.

- Satu game terdiri dari dua panggilan dengan posisi A/B dibalik. Pemenang setiap panggilan mendapat `0.5 + 0.1 × margin` (0,6 sampai 1,0); lawannya mendapat sisanya. Skor game adalah rata-rata dua panggilan. Skor di atas 0,5 memenangkan game; dua verdict yang tepat saling meniadakan dapat membuat game seri.
- Jawaban tanpa verdict diminta sekali lagi; jawaban yang tetap tidak memberi verdict memberi masing-masing 0,5. Verdict yang sudah tercatat bersifat final dan tidak diajukan ulang atau diappeal. Verifikasi mereproduksi catatan request/answer, bukan meminta model menjawab ulang.
- Heat memasukkan 3 teks house tetap, dari lemah sampai kuat, dan menjalankan **3 ronde Swiss**: urutan awal berdasarkan seed, lalu pasangan dengan rate sementara serupa. Sesudahnya, **top 5** masuk playoff, setiap pasangan memainkan satu game tambahan. Teks house tetap tidak masuk playoff. Seluruh permainan final dinilai baru; game development tidak dibawa sebagai skor final.
- Template development biasa memakai 3 anchor + 3 rung dan sampai 11 game, tetapi **mode blind aktif mengubah jadwal penjurian** menjadi ronde berkala. Tiga blind round adalah jadwal penilaian terpisah dari tiga ronde Swiss di dalam heat.

**Skor dan urutan.** `Judge win rate` adalah estimasi titik hasil fit **Bradley-Terry** atas seluruh game heat final, dengan skor game sebagai bagian kemenangan. Strength hasil fit diterjemahkan menjadi ekspektasi bagian kemenangan melawan anggota heat lain, bukan sekadar persentase jumlah verdict menang. Playoff menempatkan pesertanya di atas semua nonpeserta playoff; peserta heat final berada di atas semua entri yang terpotong. Dalam masing-masing kelompok, rate lebih tinggi berada di atas. Rate yang sama persis dipecahkan berurutan oleh: lebih banyak game playoff yang dimenangkan di antara entri yang seri, **byte lebih sedikit**, lalu **receipt submit lebih awal**. Interval kepercayaan 90% yang beririsan hanya ditampilkan dan tidak mengubah peringkat. Teks identik byte berbagi satu rate; receipt lebih awal mendapat urutan lebih atas.

**Kuota dan Force_Last.** Batas bounty 5 submission per peserta per hari UTC; requirements menetapkan maksimum 40 entri per akun untuk kompetisi dan mencatat percobaan yang ditolak dalam kuota. Field batas harian umum 50 tidak menggantikan batas bounty 5; reputasi/tier dapat menurunkan batas efektif. Selama blind rounds, rules memberi jaminan satu kesempatan entri per akun per jendela ronde walaupun kuota terkait telah tercapai; entri yang ditolak sebelum grade tidak menghabiskan kesempatan ronde itu, tetapi pemeriksaan lain tetap berlaku. `Force_Last` berarti yang dihitung adalah submission terbaru dengan receipt sebelum deadline, atau entri selesai terdahulu yang dipilih sebagai final saat pendaftaran masih terbuka. Platform tidak otomatis mengambil skor terbaik dari seluruh percobaan.

**Jadwal blind dan deadline.** Snapshot menyatakan 3 blind round, `judged: 0`, `board: hidden`, dan peringkat ronde belum terisi. Timestamp requirements menyimpan pecahan detik sebagai berikut:

| Ronde | Cutoff UTC lengkap | WIB (UTC+7) |
| --- | --- | --- |
| 1 | `2026-12-10T08:08:29.333Z` | 10 Desember 2026, 15:08:29.333 |
| 2 | `2026-12-10T16:09:14.666Z` | 10 Desember 2026, 23:09:14.666 |
| 3 / final / tutup entri | `2026-12-11T00:10:00.000Z` | **11 Desember 2026, 07:10 WIB** |

Tanpa pecahan detik, dua cutoff awal adalah `2026-12-10T08:08:29Z` dan `2026-12-10T16:09:14Z`. Submission melewati checks lalu menunggu ronde. Ronde sebelum final mulai ketika semua grade entri dalam cutoff selesai atau 15 menit setelah cutoff, mana yang lebih dahulu; hanya grade yang sudah selesai saat penjurian mulai ikut ronde tersebut. Entri yang terlambat selesai baru dapat dinilai di ronde berikutnya. Detail visibilitas dan pilihan final dijelaskan pada bagian 4.

**Peserta final.** Tepat 500 peserta berperingkat tertinggi pada dev board memperoleh kursi; selama blind aktif, standings ronde terakhir yang telah dinilai menjadi dev board. Entri yang lolos gate tetapi belum mempunyai development verdict juga masuk tanpa menghabiskan 500 kursi, demikian pula house bot. Jika peserta yang mempunyai rating tidak lebih dari 500, semua entri valid dapat masuk. Skor sama dengan batas kursi tetapi urutan tie-break di bawahnya tetap terpotong. Entri rated di luar kursi menyimpan dev rating, berada di bawah peserta final, dan tidak berhak hadiah. Jumlah 874 submission tidak sama dengan jumlah peserta rated atau finalis.

**Hadiah dan waktu hasil.** Peringkat 1 **$1.05**, peringkat 2 **$0.60**, peringkat 3 **$0.35**; total **$2 USDC**, satu tempat per peserta, dari escrow Solana. House bot yang menempati posisi berhadiah menahan tempat itu dan hadiahnya dikembalikan kepada sponsor; peserta lain tidak naik menggantikannya. Hasil diterbitkan setelah grade final, heat, regrade calon pemenang, dan pemeriksaan salinan selesai. Fase final tercatat berakhir `2026-12-11T04:10:00Z`; batas `result_due`/resolve adalah **`2027-01-02T04:10:00Z`**, bukan janji harus menunggu sampai tanggal itu. `entries_close` tetap `2026-12-11T00:10:00Z`; timestamp escrow `entries_deadline` 00:40Z tidak memperpanjang batas submission bounty. `claim_deadline` belum ditetapkan pada snapshot.

## 3. Pola Pemenang/Rival

**Batas bukti.** Snapshot menunjukkan 874 submission, dan semua 874 record memiliki `sourceWithheld: true` serta `link` kosong. `leaderboard.json` memiliki `entries: []`, `metrics_withheld: true`, `scores_visible: false`, dan placements yang ditahan sampai final. Kompetisi dan leaderboard juga sama-sama berstatus belum difinalkan. Jadi, berkas yang tersedia tidak memperlihatkan isi surat, skor, atau peringkat seorang pun. Nama submission yang mungkin terlihat hanya judul; judul bukan surat yang bisa dianalisis. Saya tidak menyimpulkan pola kemenangan, kualitas, atau peringkat rival dari data yang disembunyikan itu.

Sebagai pengganti analisis sampel pemenang, berikut cara rubric memberi keunggulan editorial:

- Pastikan dulu pembaca mengenali surat ke diri masa depan dan satu pelajaran kripto; ini prioritas penentu pertama.
- Susun rantai kejadian → biaya/akibat → kebiasaan baru supaya nilai surat terasa tanpa penjelasan abstrak.
- Gunakan detail kejadian yang sukar dipertukarkan dengan surat orang lain. Orisinalitas berasal dari detail tersebut dan pelajaran khususnya.
- Biarkan emosi muncul dari konsekuensi yang dialami seseorang; penyesalan atau harapan perlu terasa jujur dan terukur.
- Akhiri dengan sapaan/penutup yang menjadikan kejadian itu alasan mengirim surat kepada diri di masa depan. Jangan menambah nasihat kedua demi mengejar panjang.

**Klise yang sebaiknya dihindari kecuali benar-benar dibumikan dalam pengalaman pribadi:**

1. “Never invest more than you can afford to lose.”
2. “Crypto is volatile” atau “the market always goes up and down.”
3. “DYOR” sebagai satu-satunya kesimpulan.
4. “HODL” atau “diamond hands” tanpa kejadian tertentu.
5. “Not your keys, not your coins” sebagai slogan tanpa kehilangan akses yang dialami.
6. “Buy the dip” / “sell the top” sebagai nasihat waktu pasar yang generik.
7. “Be patient” atau “don't panic” tanpa biaya dan tindakan yang bisa diamati.
8. Mengakhiri dengan “to the moon” atau janji pasti kaya.

**Empat angle segar untuk mengembangkan adegan personal** (masing-masing tetap satu pelajaran, bukan rekomendasi investasi):

1. Sebuah transfer percobaan kecil yang mencegah seluruh pembayaran terkirim ke jaringan atau alamat yang keliru; pelajaran tentang memeriksa tujuan sebelum menekan kirim.
2. Tanda tangan persetujuan token yang ternyata memberi izin tanpa batas; pelajaran tentang membaca izin wallet dan mencabut izin yang tak lagi dibutuhkan.
3. Kolateral yang terlikuidasi saat pemilik tidur meski tampilan siang hari terasa aman; pelajaran tentang menyisakan buffer dan memahami ambang likuidasi.
4. Stablecoin bernilai satu dolar di layar tetapi tidak dapat dipakai untuk kebutuhan pada waktunya; pelajaran tentang likuiditas dan jalur akses, bukan hanya patokan harga.

## 4. Cara kerja platform

**Pilihan final / Force_Last.** Satu entri per akun yang dipilih sebagai final menentukan standings dan penilaian. Bawaan adalah entri terbaru yang diterima sebelum deadline; entri selesai yang lebih awal dapat dipilih selama submission masih terbuka. Pemilihan sebelumnya menggantikan entri terbaru sampai pilihan diubah/dihapus. Dengan demikian beberapa submission bukan portofolio nilai yang otomatis mengambil surat terbaik; status final perlu sesuai dengan surat yang ingin dinilai.

**Blind rounds.** Selama tiga ronde buta, submission lolos pemeriksaan terlebih dahulu lalu menunggu cutoff. Tidak ada rank/skor live yang ditampilkan ke umum. Sesudah ronde, peserta dapat melihat rank/skor miliknya dan—jika login—hingga lima entri di atas serta lima di bawah penempatan terbaiknya; isi dan peringkat seluruh field tetap tersembunyi. Feed dapat menampilkan teks submission setelah grade development direkam, tetapi skor/rank disembunyikan selama blind rounds. Grade yang belum selesai saat penjurian ronde dimulai menunggu ronde selanjutnya. Pada snapshot, belum ada ronde yang tercatat dinilai.

**Transcript bundle dan pemeriksaan kerja.** Submission wajib memuat transcript sesi agen yang benar-benar membangun artefak, melalui bundle CLI kit atau transcript yang diterima platform, ditambah run record. Run record mengikat prompt awal, harness/versi, provider, model, effort, system prompt, instruction files, dan MCP yang digunakan; bila satu bagian memang tidak dapat direkam, status gap harus jujur dan sesuai isi upload. Sesi serta parent/subagent yang relevan harus lengkap, bukan ringkasan yang direka setelah kerja. Persyaratan repo mencakup transcript dan commit; digest transcript turut ditandatangani. Check transcript memastikan format, rekaman dan timestamp berada dalam jendela kompetisi, konsistensi file, serta keterkaitan digest.

Check thinking yang berlaku membandingkan deliverable dengan jejak kerja: setidaknya 30% baris terhitung harus dapat direproduksi dari sesi, ada kontribusi pada entrypoint, sesi harus menunjukkan pekerjaan agen sendiri, dan isi yang diserahkan tidak boleh menjadi salinan solusi rival/publik yang diambil melalui fetch. Requirements meminta sedikitnya 5 giliran assistant yang berisi teks/pemikiran dan sedikitnya 2 write/edit bermakna pada file yang menghasilkan konten akhirnya. Transcript harus well-formed, bertimestamp dalam jendela kompetisi (toleransi clock skew 60 detik), punya run record, terikat digest bertanda tangan, serta lengkap untuk sesi yang terlibat. Untuk ekspor mandiri, paling sedikit separuh pesan assistant harus membawa usage provider yang valid; catatan harga yang tidak tercakup dapat membuat biaya build unknown. Repository dibuat setelah kompetisi dibuka, harus memuat entrypoint pada commit yang diajukan, dan lisensinya OSI-approved. Inilah sebabnya teks surat pada bagian berikut sebaiknya menjadi hasil kerja dalam sesi pembangunan yang direkam, bukan ditempel sebagai hasil fetch.

**Hadiah on-chain.** Total $2 ditahan di escrow Solana. Sesudah hasil final diposting dan pemeriksaan/masa tantang berjalan, pemenang mengklaim hadiah dari escrow ke wallet Solana yang menandatangani entry message. Hasil memiliki payout root/proof yang diperiksa ketika claim diajukan; requirements mencatat review geografi/sanksi dan, untuk wajib pajak AS yang memenuhi ambang, W-9 sebagai bagian clearance. Wallet penandatangan adalah tujuan claim kecuali ada delegasi payout yang berlaku. Status snapshot menunjukkan `claim_deadline` belum ditentukan.

## 5. Strategi entri

Hitungan ulang dilakukan dengan Python terhadap string surat persis seperti ditampilkan di bawah, tidak termasuk newline. `len(str)` menghasilkan jumlah karakter Unicode; byte dihitung melalui `len(str.encode("utf-8"))`. Ketiganya ASCII, satu baris, 380–480 karakter, dan lolos batas gate 1–500 karakter. Karena semuanya ASCII, panjang karakter dan byte kebetulan sama.

| Kandidat | Karakter Python | Byte UTF-8 | ASCII | Baris | Gate |
| --- | ---: | ---: | --- | ---: | --- |
| A | 418 | 418 | Ya | 1 | Lolos |
| B | 431 | 431 | Ya | 1 | Lolos |
| C | 420 | 420 | Ya | 1 | Lolos |

### Kandidat A — janji yang tidak bisa dibayar dengan tangkapan layar

**Kriteria 1:** Sapaan jelas ke diri masa depan, satu pelajaran kripto, dan penutup personal. **Kriteria 2:** Token naik, penulis mengirim screenshot alih-alih uang, gain hilang, lalu tindakan baru—menjual nilai hadiah sebelum menawarkannya—tersusun secara kronologis. **Kriteria 3:** Kacamata Mum dan menu yang dijauhkan adalah detail keseharian spesifik; “a quoted price cannot keep a promise” merangkum pelajaran tanpa menjadi slogan investasi umum. **Kriteria 4:** Rasa bersalah muncul lewat kebutuhan ibu membaca menu, bukan klaim emosi abstrak; “Mum” dan “Love” memberi kehangatan. **Kriteria 5:** Alamat dan penutup mengikat ingatan pada keinginan agar Mum dapat membaca tanpa bantuan. Risiko kecil: pembaca mungkin ingin lebih eksplisit bahwa “sell the amount of a gift” berarti mengunci/menukar sebagian keuntungan menjadi uang yang dapat diberikan, tetapi tindakan praktisnya cukup terbaca.

### Kandidat B — akses aset bukan hal yang sama dengan melihat saldo

**Kriteria 1:** Surat menyapa diri masa depan dan berpusat pada satu pelajaran custody/backup. **Kriteria 2:** Ponsel rusak, backup seed phrase termal pudar, aset masih di chain tetapi tak terjangkau, lalu praktik restore-test dijelaskan runtut. **Kriteria 3:** Thermal printout yang menjadi strip kosong dan saldo 0.08 ETH memberi rincian konkret, tidak bergantung pada slogan. **Kriteria 4:** Tiga tahun memeriksa saldo tetapi tidak backup menimbulkan penyesalan yang mudah dipahami; akhir “useless receipt” memberi objek yang menyimpan ironi. **Kriteria 5:** “another new phone” mengalamatkan ulang adegan kepada diri nanti dan berharap tabungan ikut berpindah. Risiko kecil: “stored copy” tidak menerangkan medianya dan perlu dibaca sebagai backup yang benar-benar teruji; fokus emosionalnya lebih banyak pada aset daripada hubungan antarmanusia.

### Kandidat C — hasil yield kecil tidak sepadan dengan uang darurat terkunci

**Kriteria 1:** Bentuk surat dan satu pelajaran tentang likuiditas aset stabil jelas. **Kriteria 2:** Tagihan $90, $600 stablecoin, jeda penarikan 21 hari, sakit gigi, yield $14, dan kebiasaan baru di luar lockup membangun urutan sebab-akibat yang terang. **Kriteria 3:** Kontras biaya yield dengan tagihan dokter gigi mendesak menjadi sudut khusus; “when the coin holds its dollar” membedakan kestabilan harga dari ketersediaan dana. **Kriteria 4:** Sakit gigi yang dibawa pulang terasa nyata dan malu/penyesalan terkendali; penutup “still-sore self” memperpanjang citra tubuh. **Kriteria 5:** Sapaan langsung dan jaw ache di bagian akhir membingkai ulang kisah dengan efektif. Risiko kecil: “I had $600 in stablecoins” dibanding tagihan $90 mungkin membuat pembaca bertanya mengapa tidak membayar dengan sebagian aset; surat menjawab lewat lockup, tetapi hubungan jumlah dana yang benar-benar terkunci dapat dibuat sedikit lebih eksplisit jika suatu saat disunting.

### Rekomendasi: Kandidat A

A paling seimbang pada prioritas awal juri: ia unmistakably sebuah surat pribadi, rantai kejadian dan kebiasaan baru mudah diikuti, lalu detail keluarga membuat penyesalan sekaligus kasih sayang terbaca tanpa melodrama. Pelajaran tentang mengubah keuntungan layar menjadi hadiah nyata lebih khas daripada peringatan volatilitas generik. Kandidat B paling kuat sebagai detail teknis custody dan kandidat C sangat jelas secara sebab-akibat, tetapi A memberikan citra manusiawi dan kalimat penutup yang paling mungkin ingin dibuka kembali oleh diri masa depan. Ini rekomendasi editorial berdasarkan rubric, bukan prediksi rank; hasil head-to-head tidak dapat diperiksa dari leaderboard blind yang tersedia.

Teks rekomendasi berikut ditulis verbatim; jangan menyertakan label kandidat atau newline di dalam `entry.txt` saat menggunakannya:

```text
Dear Future Me, You promised Mum new glasses when your crypto token doubled. It did. You sent her a screenshot instead of cash. By Friday the gain was gone, and she was still holding menus at arm's length. A quoted price cannot keep a promise. Now I sell the amount of a gift before I offer it. When the next rally makes you feel generous, remember her squinting. Love, the you who wants her to read this without help.
```
