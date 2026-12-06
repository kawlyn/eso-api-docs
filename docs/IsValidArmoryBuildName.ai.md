+++
title = "IsValidArmoryBuildName"
api_version = "101051"
category = "General"
+++

# IsValidArmoryBuildName

Validates an armory build name and returns a list of naming errors if the name is invalid.

## Signature

```lua
IsValidArmoryBuildName(*string* _buildName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| buildName | string | The name of the armory build to validate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| violationCode | [NamingError|#NamingError] | A table of NamingError values indicating why the name is invalid. |

## Example

```lua
local buildName = "MyBuild"
local violations = { IsValidArmoryBuildName(buildName) }

if #violations == 0 then
    -- The name is valid
end
