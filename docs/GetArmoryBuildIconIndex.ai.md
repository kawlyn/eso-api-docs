+++
title = "GetArmoryBuildIconIndex"
api_version = "101051"
category = "General"
+++

# GetArmoryBuildIconIndex

Retrieves the icon index for a specific armory build.

## Signature

```lua
GetArmoryBuildIconIndex(luaindex buildIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| buildIndex | luaindex | The index of the armory build. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| buildIconIndex | luaindex | The icon index for the specified build. |

## Example

```lua
local iconIndex = GetArmoryBuildIconIndex(buildIndex)
