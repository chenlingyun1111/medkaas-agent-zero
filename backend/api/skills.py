"""技能库API"""
from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any
from ..core.skill_library import SkillLibrary
from ..models.schemas import SkillExecuteRequest, SkillExecuteResponse

router = APIRouter()
skill_library = SkillLibrary()


@router.get("/")
async def list_skills():
    """获取所有技能列表"""
    skills = []
    for skill_id in skill_library.list_skills():
        info = skill_library.get_skill_info(skill_id)
        skills.append({
            "skill_id": skill_id,
            "name": skill_id.replace("skill-", "").replace("-", " ").title(),
            "description": info["doc"] if info else ""
        })
    return {"skills": skills}


@router.get("/{skill_id}")
async def get_skill_info(skill_id: str):
    """获取技能详情"""
    info = skill_library.get_skill_info(skill_id)
    if not info:
        raise HTTPException(status_code=404, detail=f"Skill {skill_id} not found")
    return info


@router.post("/{skill_id}/execute", response_model=SkillExecuteResponse)
async def execute_skill(skill_id: str, request: SkillExecuteRequest):
    """执行技能"""
    try:
        result = skill_library.execute(skill_id, request.params)
        return SkillExecuteResponse(
            skill_id=skill_id,
            result=result,
            timestamp=skill_library.call_logs[-1]["timestamp"]
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"执行技能时出错: {str(e)}")


@router.get("/{skill_id}/logs")
async def get_skill_logs(skill_id: str, limit: int = 100):
    """获取技能调用日志"""
    logs = skill_library.get_call_logs(skill_id)
    return {"logs": logs[-limit:]}
