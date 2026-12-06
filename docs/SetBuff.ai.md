+++
title = "SetBuff"
api_version = "101051"
category = "General"
+++

# SetBuff

Sets the tooltip content to display information for a specific buff on a target unit.

## Signature

```lua
SetBuff(*integer* _buffSlotId_, *string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| buffSlotId | integer | The slot ID of the buff to display. |
| unitTag | string | The unit tag identifying the target unit. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
GameTooltip:SetBuff(1, "player")
