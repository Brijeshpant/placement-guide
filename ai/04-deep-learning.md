# 4. Deep learning and Transformers

[Previous](03-evaluation.md) | [All AI pages](README.md) | [Next](05-generative-ai.md)

**In short:** a neural network stacks simple layers so that each builds on the one before: edges, then shapes, then faces.

**Think of it like this.** An assembly line where each station improves the part a little. Training tells every station how to adjust, based on the finished product.

The samples use **PyTorch**.

## A network, from the ground up

One neuron: multiply each input by a weight, add them up, add a bias, then apply a non-linear step.

**Why the non-linear step?** Without it, many layers collapse into a single straight-line model. The XOR problem proves it:

```python
import torch
from torch import nn

torch.manual_seed(1)
X = torch.tensor([[0., 0.], [0., 1.], [1., 0.], [1., 1.]])
y = torch.tensor([[0.], [1.], [1.], [0.]])                  # 1 only when the inputs differ

def train(model):
    optimiser = torch.optim.Adam(model.parameters(), lr=0.05)
    loss_fn = nn.BCEWithLogitsLoss()                        # expects raw scores
    for _ in range(1000):
        optimiser.zero_grad()                               # 1. clear old gradients
        loss = loss_fn(model(X), y)                         # 2. how wrong are we?
        loss.backward()                                     # 3. who is to blame?
        optimiser.step()                                    # 4. adjust the weights
    return ((model(X) > 0).float() == y).float().mean().item()

print("straight line gets all 4 right:", train(nn.Linear(2, 1)) == 1.0)
print("one hidden layer gets all 4 right:", train(nn.Sequential(nn.Linear(2, 8), nn.ReLU(), nn.Linear(8, 1))) == 1.0)
```

Output:

```text
straight line gets all 4 right: False
one hidden layer gets all 4 right: True
```

Learn those four numbered steps by heart. Every PyTorch training loop has them.

## The parts you choose

| Part | Common choice | Why |
| --- | --- | --- |
| Activation | ReLU, GELU | Simple, and gradients survive |
| Output, two classes | One raw score with `BCEWithLogitsLoss` | |
| Output, many classes | Raw scores with `CrossEntropyLoss` | It applies softmax for you |
| Optimiser | AdamW | Works well with little tuning |
| Learning rate | Try 1e-3, or 1e-5 for fine-tuning | The most important setting |

**Epoch:** one pass over all the data. **Batch:** the examples used in one step.

## When training goes wrong

| What you see | Likely cause | Try |
| --- | --- | --- |
| Loss is `nan` | Learning rate too high, bad input | Lower it, clip gradients, check the data |
| Loss does not fall | A bug, or a rate too low | Overfit 10 examples first. If you cannot, it is a bug |
| Training good, validation poor | Overfitting | More data, dropout, weight decay, early stopping |
| Different results each run | Random start | Fix seeds, and report several runs |

- **Vanishing gradients:** signals shrink through many layers, so early layers stop learning. **Residual connections**, normalisation and ReLU help.
- **Dropout** switches off random units in training, so the network does not depend on a few.
- Call `model.eval()` before testing. It turns dropout off.

## CNNs, for images

A small **filter** slides over the image, using the same weights everywhere. So it needs few weights, and finds a pattern wherever it appears.

```python
import torch
from torch import nn

image = torch.zeros(1, 3, 32, 32)                      # batch, colours, height, width
layer = nn.Conv2d(3, 16, kernel_size=3, padding=1)
print(tuple(layer(image).shape))                       # size kept by the padding
print(tuple(nn.MaxPool2d(2)(layer(image)).shape))      # pooling halves it
print(sum(p.numel() for p in layer.parameters()))      # (3x3x3 + 1) x 16
```

Output:

```text
(1, 16, 32, 32)
(1, 16, 16, 16)
448
```

**Output size** = (size - kernel + 2 x padding) / stride + 1.

**Transfer learning:** start from a model trained on millions of images, replace the last layer, and train that. With a few hundred photos this usually beats starting from nothing.

## RNN and LSTM, briefly

They read a sequence one step at a time, carrying a memory. LSTM adds **gates** that decide what to keep and forget. They are slow, because each step waits for the last, and they struggle with long text. Transformers replaced them for most language work.

## Attention: the idea behind LLMs

In "The trophy did not fit in the bag because **it** was too big", what does "it" mean? Attention lets each word look at the others and take more from the relevant ones.

![Each word asks a question, and takes most from the best match](images/ai-attention.svg)

- **Query:** what am I looking for?
- **Key:** what do I offer?
- **Value:** what do I pass on if chosen?

```python
import torch

def attention(q, k, v, causal=False):
    scores = q @ k.transpose(-2, -1) / k.shape[-1] ** 0.5     # match every query with every key
    if causal:                                                # do not look at future words
        future = torch.triu(torch.ones_like(scores), diagonal=1).bool()
        scores = scores.masked_fill(future, float("-inf"))
    weights = scores.softmax(dim=-1)                          # each row adds up to 1
    return weights @ v, weights

torch.manual_seed(0)
words = torch.randn(4, 8)                                     # 4 words, 8 numbers each
out, weights = attention(words, words, words, causal=True)
print(tuple(out.shape), tuple(weights.shape))
print((weights > 0).int().tolist())                           # who can see whom
```

Output:

```text
(4, 8) (4, 4)
[[1, 0, 0, 0], [1, 1, 0, 0], [1, 1, 1, 0], [1, 1, 1, 1]]
```

**Why divide by the square root of the size?** Long vectors give large scores. Softmax would then choose one word almost completely, and gradients would vanish.

## The Transformer

One block: **attention**, then a small **feed-forward** network, each with a residual connection and normalisation. Stack dozens of them.

| Part | Job |
| --- | --- |
| Multi-head attention | Several attentions at once, each free to look for something different |
| Position information | Attention ignores order, so position must be added |
| Causal mask | In a text generator, a word sees only earlier words |

| Kind | Sees | Good for | Example |
| --- | --- | --- | --- |
| Encoder | Both directions | Classifying, embeddings | BERT |
| Decoder | Only earlier words | Writing text | GPT-style models |
| Both | | Translation | T5 |

**The cost:** every word looks at every other, so double the text means about four times the attention work.

## Common mistakes

- Applying softmax **and** `CrossEntropyLoss`.
- Forgetting `zero_grad()`. Gradients keep adding up.
- Training a large network on 500 rows of a table. Use boosting.
- Never looking at the images or text the model gets wrong.

## Interview questions

**Why start weights at random and not at zero?**  
With equal weights, all units in a layer get the same gradient and stay identical.

**Batch norm or layer norm?**  
Batch norm uses statistics across the batch. Layer norm works within one example, so it suits Transformers and any batch size.

**Why are Transformers faster to train than RNNs?**  
All positions are processed at once, so they use GPUs fully.

**What is fine-tuning?**  
Continuing to train a ready-made model on your data, usually with a small learning rate.

**Why use GPUs?**  
They do thousands of small multiplications at once, which is what matrix multiplication needs.

## Exercises

1. Train a small classifier on Fashion-MNIST, and plot both loss curves.
2. Do the same task with transfer learning. Compare time and accuracy.
3. Write the attention function from memory, and explain each line aloud.

---

[Previous](03-evaluation.md) | [All AI pages](README.md) | [Next](05-generative-ai.md)
