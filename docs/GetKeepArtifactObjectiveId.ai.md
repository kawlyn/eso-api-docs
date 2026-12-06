+++
title = "GetKeepArtifactObjectiveId"
api_version = "101051"
category = "General"
+++

# GetKeepArtifactObjectiveId

Retrieves the objective ID for an artifact keep.

## Signature

```lua
GetKeepArtifactObjectiveId(keepId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| objectiveId | integer | The ID of the artifact objective. |

## Example

```lua
local objectiveId = GetKeepArtifactObjectiveId(keepId)
if objectiveId ~= 0 then
    local _, artifactType, artifactState = GetObjectiveInfo(keepId, objectiveId, battlegroundContext)
end
