const { Client, LocalAuth } = require('whatsapp-web.js');
const qrcode = require('qrcode-terminal');

const client = new Client({
    authStrategy: new LocalAuth(),
    puppeteer: {
        args: ['--no-sandbox', '--disable-setuid-sandbox']
    }
});

// Konfigirasyon RG Création
const ADMIN_NON = "Robenson";
const ADMIN_SURNON = ["ozil", "prado"];
const sevis_rg = [
    "Tableau PVC", "Tableau Lumineux", "Tableau Métallique",
    "Teintage de vitre", "Plaque d'honneur", "Impression sur Maillot",
    "Impression sou Képi", "Objets Personnalisés", "Porte-clés",
    "Tasse", "Assiette", "Tombler", "Poche Téléphone"
];

const mo_kle_salitasyon = ["bonjou", "bonswa", "alo", "salut", "hey", "waw", "yo", "kolega", "bsw", "bjr", "slm", "sa k pase", "sak pase"];
const mo_kle_biznis = [
    "wi", "ui", "we", "wé", "oux", "ouii", "ouff", "yea", "yes", "wè",
    "dk", "ok", "okey", "okay", "dko", "oki", "net", "nèt", "antouka", "yap", "humm", "hum", "enben", "anben", "map tann",
    "sèvis", "sevis", "katalòg", "katalog", "sa n fè", "sa nou fè", "sa n vann", 
    "enfòmasyon", "enfo", "info", "achte", "kòmande", "komande", "enterese", "enterezo",
    "banm we", "banm wè", "montrem", "montre m", "wè sa n genyen"
];
const mo_kle_tout_sevis = [
    "tablo", "tableau", "pvc", "lumineux", "lumine", "métallique", "metalik",
    "teintage", "vitre", "vit", "teinte", "plaque", "plak", "honneur", "onè",
    "maillot", "mayo", "chemiz", "t-shirt", "képi", "kepi", "bònè", "bone",
    "objet", "pèsonalize", "personalise", "porte-clés", "pòt kle", "pot kle",
    "tasse", "tas", "gode", "assiette", "asiyet", "plat", "tombler", "tomblo", 
    "tumbler", "poche", "pòch", "poch", "telefòn", "telefon"
];

// Afiche QR Code nan tèminal pou skane
client.on('qr', (qr) => {
    console.log('=== SKANE QR CODE SA A AK WHATSAPP ROBENSON AN ===');
    qrcode.generate(qr, { small: true });
});

client.on('ready', () => {
    console.log('Bot RG Création an konekte 100% ak WhatsApp!');
});

client.on('message', async msg => {
    const mesaj = msg.body.toLowerCase().trim();
    
    const gen_salitasyon = mo_kle_salitasyon.some(mo => mesaj.includes(mo));
    const gen_rapo_ak_biznis = mo_kle_biznis.some(mo => mesaj.includes(mo));
    const gen_nenpòt_sèvis = mo_kle_tout_sevis.some(mo => mesaj.includes(mo));
    const gen_admin = ADMIN_SURNON.some(surnon => mesaj.includes(surnon)) || mesaj.includes("robenson");

    // 1. SI LI SALYE SÈLMAN
    if (gen_salitasyon) {
        await msg.reply("Yo! Byenveni nan RG Création. Èske ou ta renmen m ba w enfòmasyon sou sèvis nou yo?");
    }
    // 2. SI LI MANDE YON SÈVIS DIREKTÈMAN
    else if (gen_nenpòt_sèvis) {
        let repons = `Anben nèt baz! Kòmand ou an pou pwodwi sa a enterese nou anpil. Jis ban m ti detay anplis yo (kantite, style ou vle a)...\n\nMwen pral tou pase kòmand lan bay ${ADMIN_NON} (Ozil) pou n pale pri epi n kòmanse travay pou ou. Nou la nèt!`;
        await msg.reply(repons);
    }
    // 3. SI LI DI WI OSWA OK POU L WÈ LIS LA
    else if (gen_rapo_ak_biznis) {
        let lis = `Pa gen pwoblèm men baz! Men lis tout bèl sèvis nou bay nan RG Création:\n`;
        lis += `----------------------------------------\n`;
        sevis_rg.forEach(s => { lis += `✨ ${s}\n`; });
        lis += `----------------------------------------\n`;
        lis += `Si gen yonn ki enterese w, jis di m sa w bezwen an detay (kantite, style) epi m ap tou pase kontak la bay ${ADMIN_NON} (Ozil) pou n pale pri. Nou la nèt!`;
        await msg.reply(lis);
    }
    // 4. SI LI PALE SOU ADMIN LAN
    else if (gen_admin) {
        await msg.reply(`Wi baz, se ${ADMIN_NON} (Ozil / Prado) ki jere RG Création nèt. Se li k mèt afich la!`);
    }
    // 5. SI LI DI OREVWA
    else if (["orevwa", "mèsi", "mesi", "bye"].some(mo => mesaj.includes(mo))) {
        await msg.reply("Dk baz, mèsi paske w te ekri RG Création! N ap pale pita, pase yon bèl jounen.");
    }
});

client.initialize();

