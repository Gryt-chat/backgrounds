# How the pictures were made

All the pictures came out of one chat with Astra 6.3 Medium. It made 250, and we picked the 189 that are here. This page goes through the chat in order. We've quoted our messages as we wrote them, typos included.

## What went in

- `references/` has Gryt's owl designs: Gryt on its own, and 100 residents on four sheets.
- `prompts.txt` is the prompt file we wrote with Claude, an AI assistant. It describes the city, how the owls are built and the painting style. We've left out two setup lines at the top about which pictures to attach.

## The chat

**1. The first ten.** Sent with `prompts.txt` and the five reference pictures:

```
help me generate the images from thje prompt text file please
```

These ten were the first City group. We've since replaced them (step 5), and they're still in the `gryt-city-1` release.

**2. The seasons.** Pictures 11 to 50:

```
Can you generate like 50 backgrounds total? you find good topics to use. We need a ton of cute wallpapers from the lives of these owls. Also other seasons like christmas and summer and winter and so on, easter maybe or halloween and so on
and you can also draw kid birds btw... smaller versions of them?
```

**3. The other worlds.** We asked for more topics, and the model suggested eleven new collections with 200 pictures in all. We said:

```
That is great, lets do all of them?
```

That's pictures 51 to 250. The model wrote its own prompt for each scene. The chat doesn't show those, so we can't include them.

**4. The eyes.** The owls kept smiling with their eyes closed, so we asked for changes:

```
btw youa re making a hude mistake in your generations. We have other eyes than this...
They dont smile at all times?
you can see all possible expresisons hats and so on here https://ui.gryt.chat/avatars maybe go take a look, memorize or so and use them?
and keep the same drawing style..
```

It went back over the seasons too, after this:

```
No nevermind, go through them and tweak I guess.
```

**5. A new city.** Pictures 01 to 10 as they are now:

```
Btw I actually think the city pack is quite trash. Can we redo it entirely? you dont have to follow their prompts, I want you to decide what they should include... Based on your later generations now, they are all fantastic.
```

We've left out the messages about zip files and carrying on, and the one where we asked for more topics.

## Who did what

We gave it the owl designs, wrote the prompt file with Claude's help and sent those messages. The model picked the topics from picture 11 on and for the new city, named the pictures and painted every one of them. We didn't edit any picture. The only change was converting them from PNG to WebP.

`packs.json` gives each picture the messages it came from.
