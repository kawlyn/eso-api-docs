+++
title = "GetSelectionCampaignAllianceLockConflictingCharacterName"
api_version = "101051"
category = "General"
+++

# GetSelectionCampaignAllianceLockConflictingCharacterName

Returns the name of the character causing a conflict with the alliance lock for a selected campaign.

## Signature

```lua
GetSelectionCampaignAllianceLockConflictingCharacterName(luaindex campaignIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignIndex | luaindex | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| conflictingCharacterName | string:nilable | None |

## Example

```lua
local conflictingCharacterName = GetSelectionCampaignAllianceLockConflictingCharacterName(selectionIndex)
