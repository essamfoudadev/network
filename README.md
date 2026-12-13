# A two-layer network in numpy

ملخص بالعربي: شبكة عصبية صغيرة في ملف واحد: مدخلين، طبقة مخفية بـtanh، ومخرج واحد، بأوزان ثابتة.

One file that runs a forward pass through a small feedforward network by hand with numpy: two inputs, a two-neuron hidden layer with `tanh`, and one output neuron with `tanh`. The weights and biases are fixed in the file, so this is a worked example of the matrix operations rather than a model that learns.

## Stack

- Python 3
- numpy

## Run it locally

```bash
git clone https://github.com/essamfoudadev/network.git
cd network
python3 -m pip install numpy
python3 "New Text Document.py"
```

It prints one line, `Output of the network: [...]`.

## What is deliberately out of scope

- No training: no loss, no backpropagation, no gradient step.
- No dataset and no train/test split.
- The shapes are fixed at two inputs, two hidden units and one output, so nothing here accepts arbitrary input.

## Next

Add the backward pass and a small dataset, and print the loss every epoch so the learning is visible. Rename the file to `network.py` on the way; the current name is the default one Windows gives a new text file.
