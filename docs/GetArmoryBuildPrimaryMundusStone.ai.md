+++
title = "GetArmoryBuildPrimaryMundusStone"
api_version = "101051"
category = "General"
+++

# GetArmoryBuildPrimaryMundusStone

Returns the primary Mundus Stone assigned to a specific armory build index.

## Signature

```lua
GetArmoryBuildPrimaryMundusStone(luaindex buildIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| buildIndex | luaindex | The index of the armory build. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mundusStone | MundusStone | The primary Mundus Stone for the specified build. |

## Example

```lua
local buildIndex = 1
local primaryStone = GetArmoryBuildPrimaryMundusStone(buildIndex)
