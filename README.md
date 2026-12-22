# Guessing-Machine
A machine that does educated guessing.

In order to launch it from the command line or as a Python subprocess:
```bash
echo "Theodotos-Alexandreus: What will be your guess, machine?" \
  | uvx guessing-machine \
    --provider-api-key sk-proj-... \
    --github-token ghp_... 
```

Or, with a local pip installation:
```bash
pip install guessing-machine
```
Set the environment variables:
```bash
export PROVIDER_API_KEY="sk-proj-..."
export GITHUB_TOKEN="ghp_..."
```
Then:
```bash
guessing-machine -a multilogue.txt
```
Or:
```bash
guessing-machine multilogue.txt > response.txt
```
Or:
```bash
guessing-machine -a multilogue.txt > tmp && echo tmp > multilogue.txt
```

Or use it in your Python code:
```Python
# Python
import guessing_machine
```
