+++
title = "GetArmoryBuildName"
api_version = "101051"
category = "General"
+++

# GetArmoryBuildName

Retrieves the name of an armory build at the specified index.

## Signature

```lua
GetArmoryBuildName(*luaindex* _buildIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| buildIndex | luaindex | The index of the armory build. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| buildName | string | The name of the armory build. |

## Example

```lua
local buildName = GetArmoryBuildName(buildIndex)
