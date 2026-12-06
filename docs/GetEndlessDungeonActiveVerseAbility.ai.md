+++
title = "GetEndlessDungeonActiveVerseAbility"
api_version = "101051"
category = "General"
+++

# GetEndlessDungeonActiveVerseAbility

Returns the ability ID of the active verse at the specified index.

## Signature

```lua
GetEndlessDungeonActiveVerseAbility(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the active verse. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ability ID of the verse. |

## Example

```lua
local abilityId = GetEndlessDungeonActiveVerseAbility(1)
