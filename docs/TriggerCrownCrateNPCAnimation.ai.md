+++
title = "TriggerCrownCrateNPCAnimation"
api_version = "101051"
category = "General"
+++

# TriggerCrownCrateNPCAnimation

Triggers a specific animation on the Crown Crate NPC based on the provided event type.

## Signature

```lua
TriggerCrownCrateNPCAnimation(*[CrownCrateEvent|#CrownCrateEvent]* _event_, *luaindex:nilable* _rewardIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| event | [CrownCrateEvent|#CrownCrateEvent] | The type of animation to trigger on the Crown Crate NPC. |
| rewardIndex | luaindex:nilable | The index of the reward, if applicable. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
TriggerCrownCrateNPCAnimation(CROWN_CRATE_NPC_ANIMATION_TYPE_GREET_PLAYER)
