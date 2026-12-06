+++
title = "RefreshCardsInCrownCrateNPCsHand"
api_version = "101051"
category = "General"
+++

# RefreshCardsInCrownCrateNPCsHand

Refreshes the visual cards held by NPCs in the Crown Crate interface during a specific animation event.

## Signature

```lua
RefreshCardsInCrownCrateNPCsHand()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
if SYSTEMS:IsShowing("crownCrate") then
    if eventNote == IDLE_CHATTER_ANIMATION_NOTE then
        TriggerCrownCrateNPCAnimation(CROWN_CRATE_NPC_ANIMATION_TYPE_IDLE_CHATTER)
    elseif eventNote == REFRESH_DECK_FX_ANIM_NOTE then
        RefreshCardsInCrownCrateNPCsHand()
    end
end
