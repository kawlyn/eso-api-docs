+++
title = "CanUseKeepRecallStone"
api_version = "101051"
category = "General"
+++

# CanUseKeepRecallStone

Checks if the player can use the keep recall stone and returns the result.

## Signature

```lua
CanUseKeepRecallStone()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| useResult | KeepRecallStoneUseResult | The result of checking if the player can use the keep recall stone. |

## Example

```lua
local keepRecallUseResult = CanUseKeepRecallStone()
local tooltipText = GetString("SI_KEEPRECALLSTONEUSERESULT", keepRecallUseResult)
