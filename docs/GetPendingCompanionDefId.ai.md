+++
title = "GetPendingCompanionDefId"
api_version = "101051"
category = "General"
+++

# GetPendingCompanionDefId

Returns the definition ID of the companion currently pending to be summoned.

## Signature

```lua
GetPendingCompanionDefId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| pendingCompanionId | integer | The definition ID of the pending companion. |

## Example

```lua
local pendingCompanionId = GetPendingCompanionDefId()
local pendingCompanionName = GetCompanionName(pendingCompanionId)
