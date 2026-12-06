+++
title = "SetArmoryBuildIconIndex"
api_version = "101051"
category = "General"
+++

# SetArmoryBuildIconIndex

Sets the icon index for a specific armory build.

## Signature

```lua
SetArmoryBuildIconIndex(*luaindex* _buildIndex_, *luaindex* _iconIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| buildIndex | luaindex | The index of the armory build to update. |
| iconIndex | luaindex | The index of the icon to assign to the build. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local buildIndex = 1
local iconIndex = 5
SetArmoryBuildIconIndex(buildIndex, iconIndex)
