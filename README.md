# ZurichStay

Static one-page site for zurichstay.ch: furnished temporary housing in Zurich, placement with partner serviced-apartment operators.

- `public/` is deployed as-is by Netlify (no build step).
- Texts in 4 languages (DE/EN/UK/RU) live in `public/js/i18n.js`; elements use `data-i18n` keys (`data-i18n-html`, `data-i18n-ph` for placeholders, `data-i18n-alt` for image alt texts). Every new text needs a key in all four languages.
- Default language: German browsers get DE, everyone else EN; an explicit choice is remembered (`public/js/main.js`).
- Request form uses Netlify Forms (form name `anfrage`, honeypot `website`, success page `/danke.html`). Set email notifications in Netlify: Project configuration → Forms → Form notifications.
- Fonts are self-hosted in `public/fonts/` (Playfair Display and Manrope, variable, SIL Open Font License; latin, latin-ext and cyrillic subsets from Fontsource). No request goes to Google Fonts.
- Contact: info@zurichstay.ch, +41 79 885 02 39 (WhatsApp/Telegram).

## Photo credits

All photos are from Unsplash, free to use under the Unsplash License (https://unsplash.com/license), resized and saved as WebP in `public/img/`. None of them shows an apartment of a specific operator.

| File | Photographer | Source |
| --- | --- | --- |
| `hero-1920.webp`, `hero-900.webp`, `og.jpg` (background) | Henrique Ferreira | https://unsplash.com/photos/omiTbS-nb_M |
| `interior.webp` (illustrative image) | Danilo Rios | https://unsplash.com/photos/AgK_XAqSbfk |
| `area-city.webp` | Tobias Reich | https://unsplash.com/photos/HaSP_2rSh_Y |
| `area-oerlikon.webp` | Pascal Meier | https://unsplash.com/photos/oW9Eo8CwZ40 |
| `area-airport.webp` | Claudio Schwarz | https://unsplash.com/photos/hf8e9Ut4PJk |
| `area-altstetten.webp` | Ricardo Gomez Angel | https://unsplash.com/photos/AlqGrB01cyk |

Do not add photos of partner operators (Acasa, Swiss Star, …) without their written permission.
