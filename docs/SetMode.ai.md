+++
title = "SetMode"
api_version = "101051"
category = "General"
+++

# SetMode

Sets the mode of the object, affecting its behavior or state.

## Signature

```lua
SetMode(*[RotationAnimationMode|#RotationAnimationMode]* mode)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mode | RotationAnimationMode | Sets the mode of the object. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
self:SetMode(ZO_QUEST_JOURNAL_MODE.QUESTS)
