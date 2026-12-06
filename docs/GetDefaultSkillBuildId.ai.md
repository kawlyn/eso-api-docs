+++
title = "GetDefaultSkillBuildId"
api_version = "101051"
category = "General"
+++

# GetDefaultSkillBuildId

Returns the ID of the player's default skill build.

## Signature

```lua
GetDefaultSkillBuildId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| skillBuildId | integer | The ID of the player's default skill build. |

## Example

```lua
local defaultId = GetDefaultSkillBuildId()
if defaultId == 12345 then
    print("This is the default build.")
end
