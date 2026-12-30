# How Gryt City was made

All 50 pictures came out of one chat with Astra 6.3 Medium. This folder has everything we gave it, and this page goes through the chat in order.

## What went in

- `references/` has Gryt's owl designs: Gryt on its own, and 100 residents on four sheets. The prompt asks the model to use them.
- `prompts.txt` is the prompt file we wrote with Claude, an AI assistant. It describes the city, how the owls are built and the painting style. We've left out two setup lines at the top about which pictures to attach. The five pictures in `references/` are everything the model got.

## The chat

**First message**, sent with `prompts.txt` and the five reference pictures:

```
help me generate the images from thje prompt text file please
```

That made pictures 01 to 10:

- 01 Gryt City is step 1 in the file.
- 02 to 09 are the eight moments in step 2.
- 10 The Endless Scarf is step 3, where the file asks it to surprise us.

**Second message**, in the same chat:

```
Can you generate like 50 backgrounds total? you find good topics to use. We need a ton of cute wallpapers from the lives of these owls. Also other seasons like christmas and summer and winter and so on, easter maybe or halloween and so on
and you can also draw kid birds btw... smaller versions of them?
```

That made pictures 11 to 50. It sorted all 50 into the five groups, with the first ten as City.

## Who did what

We gave it the owl designs, wrote the prompt file with Claude's help and sent those two messages. The model picked the topics for 11 to 50, named all 50 pictures and painted every one of them. We didn't edit any picture. The only change was converting them from PNG to WebP.

`packs.json` gives each picture the prompt it came from.
