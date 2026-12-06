+++
title = "GetFenceSellTransactionInfo"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetFenceSellTransactionInfo

Returns the total number of sells allowed, the number of sells used, and the time remaining until the sell limit resets.

## Signature

```lua
GetFenceSellTransactionInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| totalSells | integer | The total number of sells allowed. |
| sellsUsed | integer | The number of sells used. |
| resetTimeSeconds | integer | The time remaining until the sell limit resets, in seconds. |

## Example

```lua
local totalSells, sellsUsed, resetTimeSeconds = GetFenceSellTransactionInfo()
