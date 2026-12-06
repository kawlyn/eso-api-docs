+++
title = "SetArmoryBuildName"
api_version = "101051"
category = "General"
+++

# SetArmoryBuildName

Sets the name of an armory build at the specified index.

## Signature

```lua
SetArmoryBuildName(luaindex buildIndex, string buildName)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| buildIndex | luaindex | The index of the armory build. |
| buildName | string | The new name for the armory build. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetArmoryBuildName(1, "My Build")
