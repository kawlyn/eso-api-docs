+++
title = "GetTributePatronRequirementIconPath"
api_version = "101051"
category = "General"
+++

# GetTributePatronRequirementIconPath

Returns the icon path for a specific tribute patron requirement type.

## Signature

```lua
GetTributePatronRequirementIconPath(*[TributePatronRequirement|#TributePatronRequirement]* _requirementType_, *integer* _param1_, *integer* _param2_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| requirementType | [TributePatronRequirement|#TributePatronRequirement] | The type of tribute patron requirement. |
| param1 | integer | None |
| param2 | integer | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| iconPath | string | The icon path string for the requirement. |

## Example

```lua
self.typeIconTexture:SetTexture(GetTributePatronRequirementIconPath(self.requirementType, self.param1, self.param2))
