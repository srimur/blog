You've been staring at the same function for twenty minutes. It *should* work. You've read it line by line. The logic is sound. And yet, the bug persists. What's happening isn't a code problem — it's a brain problem.

## Confirmation Bias in the IDE

When you write code, you develop a mental model of what it does. When you debug that code, you're not reading it fresh — you're reading it through the lens of what you *intended* it to do. This is textbook confirmation bias: you see what you expect to see.

This is why rubber duck debugging works. Explaining code to an inanimate object forces you to read what's *actually there*, not what your mental model says should be there.

## The Sunk Cost of Clever Code

There's a second psychological trap: the sunk cost fallacy applied to architectural decisions. You spent three days building an elegant abstraction. It's beautiful. It's also the source of the bug. But admitting that means admitting those three days were misspent. So you look everywhere else first.

> The fastest way to find a bug is to question the code you're most proud of.

## Ego and Error Messages

Research in cognitive psychology shows that people are worse at finding errors in their own writing than in others'. The same applies to code. Your ego has skin in the game. Every bug is a tiny admission of fallibility, and your subconscious would really prefer to blame the compiler.

## What the Science Suggests

- **Take breaks** — cognitive fixation is real, and stepping away resets your perceptual frame
- **Read code backwards** — going bottom-to-top defeats your narrative expectations
- **Pair program** — a second brain doesn't share your confirmation bias
- **Write tests first** — they're a contract with your future, biased self

## The Bigger Lesson

Debugging is a microcosm of rational thinking. The skills that make you a good debugger — questioning assumptions, following evidence over intuition, separating identity from ideas — are the same skills that make you a clear thinker in every other domain.

Your code has bugs. So does your thinking. The methodology for fixing both is the same.
