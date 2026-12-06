+++
title = "GetKeepName"
api_version = "101051"
category = "General"
+++

# GetKeepName

Returns the name of the keep associated with the provided keep ID.

## Signature

```lua
GetKeepName(keepId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| keepName | string | The name of the keep. |

## Example

```lua
local keepName = GetKeepName(keepId)
local message = zo_strformat(SI_CAMPAIGN_ARTIFACT_TAKEN, playerName, allianceName, artifactName, keepName, GetCampaignName(campaignId))
