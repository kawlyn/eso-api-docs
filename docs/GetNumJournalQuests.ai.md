+++
title = "GetNumJournalQuests"
api_version = "101051"
category = "General"
+++

# GetNumJournalQuests

Returns the total number of quests currently in the journal.

## Signature

```lua
GetNumJournalQuests()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numQuests | integer | The number of quests in the journal. |

## Example

```lua
local showAssistedKeybind = GetNumJournalQuests() > 1 or IsZoneStoryTracked()
