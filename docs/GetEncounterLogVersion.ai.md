+++
title = "GetEncounterLogVersion"
api_version = "101051"
category = "General"
+++

# GetEncounterLogVersion

Returns the current version number of the encounter log format.

## Signature

```lua
GetEncounterLogVersion()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| version | integer | The current version number of the encounter log format. |

## Example

```lua
local version = GetEncounterLogVersion()
CHAT_ROUTER:AddSystemMessage(string.format("Encounter log version: %u", version))
