+++
title = "GetCompanionGender"
api_version = "101051"
category = "General"
+++

# GetCompanionGender

Returns the gender of the specified companion.

## Signature

```lua
GetCompanionGender(*integer* _companionId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| companionId | integer | The ID of the companion. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| gender | [Gender|#Gender] | The gender of the companion. |

## Example

```lua
local companionId = GetActiveCompanionDefId()
local companionGender = GetCompanionGender(companionId)
