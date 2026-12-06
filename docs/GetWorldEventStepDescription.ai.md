+++
title = "GetWorldEventStepDescription"
api_version = "101051"
category = "General"
+++

# GetWorldEventStepDescription

Returns the description text for a specific world event step definition ID.

## Signature

```lua
GetWorldEventStepDescription(*integer* _stepDefId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| stepDefId | integer | The definition ID of the world event step. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description text of the world event step. |

## Example

```lua
local description = GetWorldEventStepDescription(stepDefId)
self:SetSubLabelText(description)
