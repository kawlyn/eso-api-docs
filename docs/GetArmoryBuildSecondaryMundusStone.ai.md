+++
title = "GetArmoryBuildSecondaryMundusStone"
api_version = "101051"
category = "General"
+++

# GetArmoryBuildSecondaryMundusStone

Returns the secondary mundus stone for a specific armory build index.

## Signature

```lua
GetArmoryBuildSecondaryMundusStone(luaindex buildIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| buildIndex | luaindex | The index of the armory build. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mundusStone | [MundusStone|#MundusStone] | The ID of the secondary mundus stone equipped in the build. |

## Example

```lua
local secondaryStone = GetArmoryBuildSecondaryMundusStone(buildIndex)
