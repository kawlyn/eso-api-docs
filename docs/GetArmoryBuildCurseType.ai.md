+++
title = "GetArmoryBuildCurseType"
api_version = "101051"
category = "General"
+++

# GetArmoryBuildCurseType

Retrieves the curse type associated with a specific armory build index.

## Signature

```lua
GetArmoryBuildCurseType(luaindex buildIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| buildIndex | luaindex | The index of the armory build. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| curseType | CurseType | The curse type of the armory build. |

## Example

```lua
local buildIndex = 1
local curseType = GetArmoryBuildCurseType(buildIndex)
