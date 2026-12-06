+++
title = "GetActiveCompanionDefId"
api_version = "101051"
category = "General"
+++

# GetActiveCompanionDefId

Returns the definition ID of the currently active companion.

## Signature

```lua
GetActiveCompanionDefId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| activeCompanionDefId | integer | The definition ID of the currently active companion. |

## Example

```lua
local companionId = GetActiveCompanionDefId()
local companionName = GetCompanionName(companionId)
print(companionName)
