// Lab 6 - Your first Claude API call (JavaScript / Node.js 18+).
//
// Run:
//   npm install @anthropic-ai/sdk
//   export ANTHROPIC_API_KEY="sk-ant-..."
//   node hello_claude.mjs

import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic(); // reads ANTHROPIC_API_KEY from your environment

const message = await client.messages.create({
  model: "claude-sonnet-5-5",
  max_tokens: 500,
  system: "You help small-business owners. Keep answers short.",
  messages: [
    {
      role: "user",
      content:
        "Give me three ideas to get more repeat customers for a coffee shop.",
    },
  ],
});

console.log(message.content[0].text);
const { input_tokens, output_tokens } = message.usage;
console.log(`\n[Tokens - in: ${input_tokens}, out: ${output_tokens}]`);
