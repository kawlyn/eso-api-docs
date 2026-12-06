+++
title = "IsRumorPending"
api_version = "101051"
category = "General"
+++

# IsRumorPending

Checks if a specific rumor is currently pending.

## Signature

```lua
IsRumorPending(integer rumorId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rumorId | integer | The unique identifier of the rumor to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPending | bool | True if the rumor is pending, false otherwise. |

## Example

```lua
local isPending = IsRumorPending(12345)
