# Discord AI Bot

A multilingual Discord AI bot powered by OpenRouter, featuring Discord Components V2, conversational memory, interactive replies and global language management.

## Features

- **OpenRouter Integration** — Supports free and paid AI models without requiring an OpenAI API key.
- **Components V2** — Clean, separate containers for questions and answers.
- **Interactive Conversations** — Continue conversations using the Reply to AI button.
- **Conversation Memory** — Individual conversation history for each user and server.
- **Multilingual Support** — 16 languages with persistent global language settings.
- **Owner Controls** — Restricted access to language management.
- **Error Handling** — Comprehensive handling of API, network and Discord errors.
- **Rate Limit Protection** — Built-in cooldowns and concurrent request management.
- **Content Safety** — Input and output safety checks.
- **Public Responses** — Native Discord interaction responses without unnecessary message deletion.

---

## Requirements

| Requirement | Details |
| :--- | :--- |
| Python | 3.11 or newer |
| discord.py | Latest version |
| aiohttp | Latest version |
| Discord | Bot token |
| OpenRouter | API key |

---

## Installation & Setup

### 1. Install Python

Download the latest version of Python for your operating system.

- Windows / Linux: [Python Downloads](https://www.python.org/downloads/)
- Android: [Termux GitHub](https://github.com/termux/termux-app)
- Android: [Termux F-Droid](https://f-droid.org/packages/com.termux/)

### 2. Install Dependencies

Open a terminal inside the project directory and run:

```bash
pip install -U discord.py aiohttp
```

### 3. Create a Discord Application

1. Visit the [Discord Developer Portal](https://discord.com/developers/applications).
2. Click **New Application**.
3. Enter a name for your application.
4. Navigate to the **Bot** section.
5. Generate or reset your bot token.
6. Copy your bot token.

> [!WARNING]
> Never share your bot token or publish it in a public repository.

### 4. Invite Your Bot

Navigate to the **Installation** section of your Discord application.

Select the following scopes:

- `bot`
- `applications.commands`

Required permissions:

- View Channels
- Send Messages
- Read Message History

Copy the generated installation link and invite the bot to your server.

### 5. Configure OpenRouter

1. Visit [OpenRouter](https://openrouter.ai/).
2. Create an account if you meet its eligibility requirements.
3. Navigate to [API Keys](https://openrouter.ai/settings/keys).
4. Create a new API key.
5. Copy the generated key.
6. Select your preferred model from the [Model Directory](https://openrouter.ai/models).

The default model is `openrouter/free`, which automatically routes requests to available free models.

### 6. Bot Configuration

Open `config/config.json` and configure the following fields:

| Field | Description |
| :--- | :--- |
| `token` | Your Discord bot token |
| `prefix` | Your preferred command prefix |
| `key` | Reserved for existing integrations |
| `openrouter_key` | Your OpenRouter API key |
| `openrouter_model` | Your preferred AI model |
| `language` | Default bot language |

> [!NOTE]
> No OpenAI or Groq API key is required.

### 7. Start the Bot

Once the configuration is complete, start the bot from the project directory:

```bash
python bot.py
```

After the bot connects and synchronizes its application commands, you can start using the AI commands in your Discord server.

---

## Commands

| Command | Description | Access |
| :--- | :--- | :--- |
| `/ai chat` | Start or continue an AI conversation | Everyone |
| `/language` | Change the global bot language | Bot Owner |

### AI Chat

Ask a question using `/ai chat`. The bot displays the question and answer in separate Components V2 containers.

Use the **Reply to AI** button to continue your conversation.

### Language Management

Use `/language` to change the bot's global language.

The selected language is automatically saved and retained after restarting the bot.

Other cogs must use the shared language utility to support global language changes.

---

## Supported Languages

| Language | Code |
| :--- | :--- |
| English | `en` |
| Hindi | `hi` |
| French | `fr` |
| Brazilian Portuguese | `pt-BR` |
| Spanish | `es` |
| German | `de` |
| Russian | `ru` |
| Arabic | `ar` |
| Japanese | `ja` |
| Korean | `ko` |
| Simplified Chinese | `zh` |
| Bengali | `bn` |
| Indonesian | `id` |
| Turkish | `tr` |
| Italian | `it` |
| Urdu | `ur` |

---

## Default Settings

| Setting | Value |
| :--- | :--- |
| AI Provider | OpenRouter |
| Default Model | `openrouter/free` |
| Supported Languages | 16 |
| Maximum Question Length | 200 Characters |
| Target Answer Length | 2,000 Characters |
| Conversation Memory | 20 Messages |
| Cached Conversations | 1,000 |
| Cooldown | 2 Requests / 15 Seconds |
| Concurrent Requests | 5 |
| Reply Button Timeout | 5 Minutes |
| API Request Timeout | 60 Seconds |

---

## Important Information

- Free model availability and rate limits depend on OpenRouter.
- Conversation memory is cleared when the bot restarts.
- Safety checks consume additional API requests.
- AI responses may contain inaccurate information.
- Model-based safety checks are not a substitute for community moderation.
- User prompts are transmitted to OpenRouter and eligible model providers.
- Keep your bot token and API credentials private.

---

## Useful Links

### Discord

- [Developer Portal](https://discord.com/developers/applications)
- [Developer Documentation](https://docs.discord.com/developers/intro)
- [Components Reference](https://docs.discord.com/developers/components/reference)
- [Discord.py Documentation](https://discordpy.readthedocs.io/)
- [Discord.py GitHub](https://github.com/Rapptz/discord.py)

### OpenRouter

- [Official Website](https://openrouter.ai/)
- [API Keys](https://openrouter.ai/settings/keys)
- [Available Models](https://openrouter.ai/models)
- [Free Models](https://openrouter.ai/models?q=free)
- [API Documentation](https://openrouter.ai/docs)
- [Service Status](https://status.openrouter.ai/)
- [Terms of Service](https://openrouter.ai/terms)

### Dependencies

- [Python](https://www.python.org/)
- [discord.py](https://pypi.org/project/discord.py/)
- [aiohttp](https://pypi.org/project/aiohttp/)

---

## Credits

Developed by **Lucifer & Slayer**

- **GitHub:** [lucifer-reborn](https://github.com/lucifer-reborn)
- **YouTube:** [@luciferr-gg](https://www.youtube.com/@luciferr-gg)
- **Discord:** `lucifer_reborn`

---

Copyright © 2026 cosmos labs.