+++
title = "GetFenceLaunderTransactionInfo"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetFenceLaunderTransactionInfo

Returns the total number of laundering transactions allowed, the number of laundering transactions used, and the time in seconds until the laundering transaction limit resets.

## Signature

```lua
GetFenceLaunderTransactionInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| totalLaunders | integer | The total number of laundering transactions allowed. |
| laundersUsed | integer | The number of laundering transactions used. |
| resetTimeSeconds | integer | The time in seconds until the laundering transaction limit resets. |

## Example

```lua
local totalLaunders, laundersUsed, resetTimeSeconds = GetFenceLaunderTransactionInfo()
if totalLaunders - laundersUsed <= 0 then
    -- Logic to handle limit reached
end
