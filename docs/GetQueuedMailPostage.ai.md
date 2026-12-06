+++
title = "GetQueuedMailPostage"
api_version = "101051"
category = "General"
+++

# GetQueuedMailPostage

Returns the postage cost for a queued mail message.

## Signature

```lua
GetQueuedMailPostage()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| postage | integer | The postage cost for a queued mail message. |

## Example

```lua
local postageAmount = GetQueuedMailPostage()
