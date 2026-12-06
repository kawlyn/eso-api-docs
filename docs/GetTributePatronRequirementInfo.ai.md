+++
title = "GetTributePatronRequirementInfo"
api_version = "101051"
category = "General"
+++

# GetTributePatronRequirementInfo

Returns information about a specific requirement for a patron, including the requirement type, quantity, and two parameters.

## Signature

```lua
GetTributePatronRequirementInfo(integer patronId, [TributePatronPerspectiveFavorState|#TributePatronPerspectiveFavorState] favorState, luaindex requirementIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | None |
| favorState | [TributePatronPerspectiveFavorState|#TributePatronPerspectiveFavorState] | None |
| requirementIndex | luaindex | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| requirementType | [TributePatronRequirement|#TributePatronRequirement] | None |
| quantity | integer | None |
| param1 | integer | None |
| param2 | integer | None |

## Example

```lua
local requirementType, quantity, param1, param2 = GetTributePatronRequirementInfo(patronId, favorState, requirementIndex)
