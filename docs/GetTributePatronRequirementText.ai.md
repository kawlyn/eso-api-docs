+++
title = "GetTributePatronRequirementText"
api_version = "101051"
category = "General"
+++

# GetTributePatronRequirementText

Returns the text for a specific requirement of a patron based on the given favor state.

## Signature

```lua
GetTributePatronRequirementText(integer patronId, [TributePatronPerspectiveFavorState|#TributePatronPerspectiveFavorState] favorState, luaindex requirementIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron. |
| favorState | [TributePatronPerspectiveFavorState|#TributePatronPerspectiveFavorState] | The favor state of the patron. |
| requirementIndex | luaindex | The index of the requirement. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| requirementText | string | The text describing the requirement. |

## Example

```lua
local text = GetTributePatronRequirementText(12345, TRIBUTE_PATRON_FAVOR_STATE_ACTIVE, 1)
