> [!IMPORTANT]
> **These pictures are AI-generated.**
>
> They were made with Astra 6.3 Medium. We steered it toward Gryt's style, and everything else in them came from the model.
>
> We're working with an artist to replace every one of them with hand-drawn art. Using AI for now let the shared browser ship with backgrounds sooner, and we'll swap in the artist's pictures as they're finished.
>
> If you'd rather not use AI art, please skip these packs.

<p align="center"><img src=".github/banner.webp" alt="Two Gryt owls wrapped in a blanket under the northern lights, with the Gryt logo and the words Gryt backgrounds" width="100%"></p>

# Gryt backgrounds

Background pictures for the shared browser in [Gryt](https://gryt.chat). Whoever runs a server can add a pack from the server settings, and then everybody on that server can pick from it.

## Prompt

All 50 pictures in Gryt City came from this one prompt:

```
Can you generate like 50 backgrounds total? you find good topics to use. We need a ton of cute wallpapers from the lives of these owls. Also other seasons like christmas and summer and winter and so on, easter maybe or halloween and so on
and you can also draw kid birds btw... smaller versions of them?
```

`packs.json` has the prompt and the model next to every picture.

## Packs

**Gryt City** has 50 pictures of the owls through a year in their town, in five groups of ten: City, Spring, Summer, Autumn and Winter.

## What's in here

- `packs.json` lists each pack and, for every picture, its file, name, group, prompt and the model that made it.
- `pictures/<pack>/` has the pictures as WebP, 1672×941.
- `scripts/build-zips.py` makes the release zips, one per group. When you add a pack in the server settings, your server downloads them. It checks each one against a sha256 it already knows before it keeps any of it.

## Licence

See [LICENSE.md](LICENSE.md).
