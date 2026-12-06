+++
title = "GetNumUnlockedArmoryBuilds"
api_version = "101051"
category = "General"
+++

# GetNumUnlockedArmoryBuilds

Returns the number of unlocked armory builds.

## Signature

```lua
GetNumUnlockedArmoryBuilds()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numBuilds | integer | The number of unlocked armory builds. |

## Example

```lua
local numBuilds = GetNumUnlockedArmoryBuilds()
self.buildCountLabel:SetText(zo_strformat(SI_ARMORY_UNLOCKED_BUILD_COUNT, numBuilds))
