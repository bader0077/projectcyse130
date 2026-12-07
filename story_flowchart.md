# Story Flowchart

You can view this diagram in GitHub, VS Code (Mermaid preview), or paste it into https://mermaid.live

```mermaid
flowchart TD
    A([Start: Create Character]) --> B[Village Square<br/>Elder Mira: Health Potion]
    B --> C[Tavern<br/>Bram and Kade]
    B --> D[Blacksmith<br/>Hilda: Sword or Shield]
    B --> E[Dark Forest<br/>Goblin Fight]
    B --> F[Wizard Tower<br/>Orin's Riddle]
    B --> G[Dragon Cave]

    C -->|Accept Kade's deal| C1[Get Smoke Bomb]
    C -->|Rent bed once| C2[Health and Mana restored]
    E -->|Win| E1[Healing Herb and Mana Potion]
    E -->|Lose| X
    E -->|Run away| B
    F -->|Solve riddle| F1[Cave Key + Amulet or 2 Mana Potions]
    F -->|Fail 3 times| F2[Try again later]

    G -->|No key| B
    G -->|Use Cave Key| H{Choose how to face Ignis}

    H -->|Fight| I[Dragon Battle]
    H -->|Speak with Amulet| P([Ending 2: The Peacemaker])
    H -->|Speak without Amulet| I
    H -->|Sneak with Smoke Bomb| T([Ending 3: The Greedy Thief])
    H -->|Sneak without Smoke Bomb| J[Angry Dragon Battle]

    I -->|Win| W([Ending 1: The Dragon Slayer])
    J -->|Win| W
    I -->|Lose| X([Game Over])
    J -->|Lose| X
```

## Branch Summaries
- **Branch 1 (Fight):** Get gear and items, then battle Ignis. Win for the Dragon Slayer ending.
- **Branch 2 (Peace):** Solve Orin's riddle, pick the Moonstone Amulet, and speak to Ignis for the Peacemaker ending.
- **Branch 3 (Greed):** Accept Kade's deal, get the Smoke Bomb, and steal the Crown for the Greedy Thief ending.
