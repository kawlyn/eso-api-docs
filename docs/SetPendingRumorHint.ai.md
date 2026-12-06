+++
title = "SetPendingRumorHint"
api_version = "101051"
category = "General"
+++

# SetPendingRumorHint

Sets the hint for a pending rumor on a tooltip control.

## Signature

```lua
SetPendingRumorHint(*integer* _pendingRumorId_, *luaindex* _hintIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| pendingRumorId | integer | The ID of the pending rumor. |
| hintIndex | luaindex | The index of the hint. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ItemTooltip:SetPendingRumorHint(rumorData:GetId(), clueIndex)
