# AI Calculator Chat

Chat da terminale con un agente **LangChain** che può chiamare due funzioni Python (tool): una somma due numeri, l'altra saluta l'utente. È un esercizio di studio, il primo sul tool use, cioè sul far decidere al modello quando usare una funzione.

## Cosa mostra

- Come trasformare una funzione in un tool con il decoratore `@tool`: la docstring dice al modello quando usarla.
- Come creare un agente con `create_agent` e leggerne la risposta in streaming.

## Avvio

Servono [uv](https://docs.astral.sh/uv/) e una API key di OpenAI, da scrivere in un file `.env`:

```
OPENAI_API_KEY=...
```

```bash
uv run main.py
```

Scrivi `quit` per uscire. Quando l'agente usa un tool, il terminale lo segnala con `Tool [calculator] has been called`.

## Limiti

La cronologia non viene conservata: ogni messaggio è indipendente dai precedenti.
