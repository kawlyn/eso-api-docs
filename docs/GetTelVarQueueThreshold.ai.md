+++
title = "GetTelVarQueueThreshold"
api_version = "101051"
category = "General"
+++

# GetTelVarQueueThreshold

Returns the integer threshold for the Imperial City Tel Var queue limit.

## Signature

```lua
GetTelVarQueueThreshold()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| telVarQueueThreshold | integer | The integer threshold for the Imperial City Tel Var queue limit. |

## Example

```lua
local threshold = GetTelVarQueueThreshold()
local message = zo_strformat(SI_LFG_LOCK_REASON_IC_TEL_VAR_LIMIT, threshold)
