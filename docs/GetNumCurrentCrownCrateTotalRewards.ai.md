+++
title = "GetNumCurrentCrownCrateTotalRewards"
api_version = "101051"
category = "General"
+++

# GetNumCurrentCrownCrateTotalRewards

Returns the total number of rewards in the currently open Crown Crate.

## Signature

```lua
GetNumCurrentCrownCrateTotalRewards()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numRewards | integer | The total number of rewards in the current Crown Crate. |

## Example

```lua
if visualSlotIndex < GetNumCurrentCrownCrateTotalRewards() then
    InitializeTooltip(ItemTooltip, self.keyboardTooltipMouseoverAreaControl, BOTTOMLEFT, 10, 0, BOTTOMRIGHT)
end
