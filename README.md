> [!IMPORTANT]
> **These pictures are AI-generated.**
>
> They were made with Astra 6.3 Medium. We gave it Gryt's owl designs and a written description of the style, and everything else in them came from the model. [`prompts/`](prompts/) has everything we gave it.
>
> We're working with an artist to replace every one of them with hand-drawn art. Using AI for now let the shared browser ship with backgrounds sooner, and we'll swap in the artist's pictures as they're finished.
>
> If you'd rather not use AI art, please skip these packs.

<p align="center"><img src=".github/banner.webp" alt="Two Gryt owls wrapped in a blanket under the northern lights, with the Gryt logo and the words Gryt backgrounds" width="100%"></p>

# Gryt backgrounds

Background pictures for the shared browser in [Gryt](https://gryt.chat). Whoever runs a server can add a pack from the server settings, and then everybody on that server can pick from it.

## How these were made

[`prompts/gryt-city/`](prompts/gryt-city/) has the prompt file, the owl designs we gave the model and the chat messages, in order. `packs.json` gives each picture the messages it came from.

## Packs

| Pack | Pictures | What's in it |
| --- | --- | --- |
| Gryt City | 42 | A year in the owls' town, in five groups: City, Spring, Summer, Autumn and Winter |
| Medieval Kingdom | 11 | Knights, feasts and a pillow siege |
| Nordic Fantasy | 17 | Fjords, trolls and a sleepy dragon |
| Magical Adventures | 16 | A moon orchard, a pocket storm and doors to other places |
| Wizard Academy | 13 | Broom practice and potions that go wrong |
| Pirates | 10 | Treasure maps, crabs and a friendly octopus |
| Cyberpunk Gryt | 14 | Neon, rain and noodles |
| Space Adventures | 9 | Moon picnics and skating on the rings |
| Around the World | 14 | From Kyoto to Oaxaca |
| Celebrations | 14 | Holidays and big days, 17 May and Midsummer among them |
| Little Gryts | 15 | The owlets, from kindergarten to bedtime |
| Gryt After Dark | 14 | Night shifts, stargazing and late trains |

## What's in here

- `packs.json` lists each pack and, for every picture, its file, name, group, prompt and the model that made it.
- `pictures/<pack>/` has the pictures as WebP, 1672×941 (three of them are a pixel narrower).
- `prompts/` has everything that went into making them.
- `scripts/build-zips.py` makes the release zips, one per group. When you add a pack in the server settings, your server downloads them. It checks each one against a sha256 it already knows before it keeps any of it.

## Licence

See [LICENSE.md](LICENSE.md).
