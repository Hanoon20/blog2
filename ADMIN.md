# Admin panel guide

Address: `https://<unga-site>/admin/`

## Mudhal thadava login (oru thadava mattum)
1. GitHub > Settings > Developer settings > Personal access tokens > Fine-grained tokens > Generate new token.
2. Repository access: "Only select repositories" > `blog2`.
3. Permissions > Repository permissions > Contents: Read and write.
4. Expiry date ondru theerndhedunga. Token-ah copy pannunga.
5. `/admin/` open panni "Sign In Using Access Token" > paste.

Token oru password maadhiri. Yaarukkum anuppa vendaam, code-la podavum vendaam.
Pothu computer-la login panna vendaam. Token leak aana GitHub-la udane delete pannunga.

## Pudhu post
1. Posts > New.
2. Title, Short description (50-200 letters), Category, Article ezhudhunga.
3. Cover image upload pannunga (automatic-ah WebP, max 1600px).
4. Template irundha "Download file" tick panni button text, file podunga.
   Download file ulla posts home page template list-la automatic-ah varum.
5. Innum mudikkala na "Draft" on pannunga.

## Save vs Publish
- **Save**: GitHub-la save aagum. Site-la innum maaraadhu.
- **Save and Publish** (Save button pakkathula irukura arrow): Netlify build aagi site-la live aagum.

Netlify credit plan-la free account-ku maasam 300 credits, ovvoru production deploy-um 15 credits
(sumaar 20 publish). Credits theerndha site pause aagum. Pala posts-ah "Save" panni,
kadaisila oru thadava "Save and Publish" pannunga. Unga plan-ah Netlify billing page-la paarunga.

## Image / file
- Images: `public/images`. Downloads: `public/downloads`. Max 10 MB.
- Upload panra ellam public. Private files, customer details podadheenga.
- Sondha images illa use panna urimai ulla images mattum podunga.

## Site settings
Site name, author bio, contact email, domain, AdSense publisher ID, ad unit IDs, social links.

## Gavanikka
- Table irukura pazhaya posts-ah markdown (raw) mode-la edit pannunga.
- Publish panni 5 nimisham aagiyum site maarala na Netlify > Deploys-la error paarunga.
- Categories pudhusa serka `src/config/site.ts` matrum `src/content.config.ts` rendayum maathanum.
- Editor version `package.json`-la `@sveltia/cms` (5.3.0) nu pin pannirukku.
