
from datetime import datetime, timedelta, timezone
from uuid import uuid4

import pytest

from app.models import Message, Project, ProjectSection
from app.services.messages import create_message, get_section_messages


@pytest.fixture
def project_with_sections(db_session):
    project = Project(key_hash=f"hash-{uuid4()}")

    sections = [
        ProjectSection(
            section_type=section_type,
            status="not_started",
            content={},
        )
        for section_type in (
            "definition",
            "feasibility",
            "technical_design",
            "scope",
            "roadmap",
        )
    ]

    project.sections = sections
    db_session.add(project)
    db_session.flush()

    return project


def test_create_message_saves_user_message(
    db_session,
    project_with_sections,
):
    project = project_with_sections
    section = project.sections[0]

    message = create_message(
        db_session,
        project.id,
        section.id,
        "user",
        "I want to build a finance management app.",
    )

    db_session.flush()

    assert message is not None
    assert message.project_id == project.id
    assert message.section_id == section.id
    assert message.role == "user"
    assert message.content == "I want to build a finance management app."


def test_create_message_saves_agent_message(
    db_session,
    project_with_sections,
):
    project = project_with_sections
    section = project.sections[0]

    message = create_message(
        db_session,
        project.id,
        section.id,
        "agent",
        "Who will be the main user of the application?",
    )

    db_session.flush()

    assert message is not None
    assert message.role == "agent"


def test_create_message_returns_none_for_missing_section(
    db_session,
    project_with_sections,
):
    message = create_message(
        db_session,
        project_with_sections.id,
        uuid4(),
        "user",
        "This section does not exist.",
    )

    assert message is None


def test_create_message_rejects_invalid_role(
    db_session,
    project_with_sections,
):
    project = project_with_sections
    section = project.sections[0]

    with pytest.raises(
        ValueError,
        match="Invalid message role.",
    ):
        create_message(
            db_session,
            project.id,
            section.id,
            "system",
            "Invalid role.",
        )


def test_create_message_does_not_use_another_project_section(
    db_session,
    project_with_sections,
):
    other_project = Project(key_hash=f"hash-{uuid4()}")
    other_section = ProjectSection(
        section_type="definition",
        content={},
    )

    other_project.sections.append(other_section)
    db_session.add(other_project)
    db_session.flush()

    message = create_message(
        db_session,
        project_with_sections.id,
        other_section.id,
        "user",
        "This section belongs to another project.",
    )

    assert message is None


def test_get_section_messages_returns_all_messages_in_order(
    db_session,
    project_with_sections,
):
    project = project_with_sections
    section = project.sections[0]

    first_date = datetime(2026, 1, 1, tzinfo=timezone.utc)

    first = Message(
        project_id=project.id,
        section_id=section.id,
        role="user",
        content="First message",
        created_at=first_date,
    )
    second = Message(
        project_id=project.id,
        section_id=section.id,
        role="agent",
        content="Second message",
        created_at=first_date + timedelta(seconds=1),
    )
    third = Message(
        project_id=project.id,
        section_id=section.id,
        role="user",
        content="Third message",
        created_at=first_date + timedelta(seconds=2),
    )

    db_session.add_all([first, second, third])
    db_session.flush()

    result = get_section_messages(
        db_session,
        project.id,
        section.id,
    )

    assert [message.id for message in result] == [
        first.id,
        second.id,
        third.id,
    ]


def test_get_section_messages_returns_empty_list(
    db_session,
    project_with_sections,
):
    project = project_with_sections
    section = project.sections[0]

    result = get_section_messages(
        db_session,
        project.id,
        section.id,
    )

    assert result == []


def test_get_section_messages_does_not_return_other_sections(
    db_session,
    project_with_sections,
):
    project = project_with_sections
    first_section = project.sections[0]
    second_section = project.sections[1]

    db_session.add_all(
        [
            Message(
                project_id=project.id,
                section_id=first_section.id,
                role="user",
                content="Definition message",
            ),
            Message(
                project_id=project.id,
                section_id=second_section.id,
                role="user",
                content="Feasibility message",
            ),
        ]
    )
    db_session.flush()

    result = get_section_messages(
        db_session,
        project.id,
        first_section.id,
    )

    assert len(result) == 1
    assert result[0].content == "Definition message"


def test_get_section_messages_does_not_return_other_projects(
    db_session,
    project_with_sections,
):
    project = project_with_sections

    other_project = Project(key_hash=f"hash-{uuid4()}")
    other_section = ProjectSection(
        section_type="definition",
        content={},
    )
    other_project.sections.append(other_section)

    db_session.add(other_project)
    db_session.flush()

    db_session.add(
        Message(
            project_id=other_project.id,
            section_id=other_section.id,
            role="user",
            content="Other project message",
        )
    )
    db_session.flush()

    result = get_section_messages(
        db_session,
        project.id,
        other_section.id,
    )

    assert result == []

def test_get_section_messages_respects_limit_and_preserves_order(
    db_session,
    project_with_sections,
):
    project = project_with_sections
    section = project.sections[0]
    start_date = datetime(2026, 1, 1, tzinfo=timezone.utc)

    messages = [
        Message(
            project_id=project.id,
            section_id=section.id,
            role="user",
            content=f"Message {index}",
            created_at=start_date + timedelta(minutes=index),
        )
        for index in range(25)
    ]

    db_session.add_all(messages)
    db_session.flush()

    result = get_section_messages(
        db_session,
        project.id,
        section.id,
        limit=20,
    )

    assert len(result) == 20
    assert [message.content for message in result] == [
        f"Message {index}" for index in range(5, 25)
    ]


def test_get_section_messages_returns_all_when_limit_is_none(
    db_session,
    project_with_sections,
):
    project = project_with_sections
    section = project.sections[0]

    messages = [
        Message(
            project_id=project.id,
            section_id=section.id,
            role="user",
            content=f"Message {index}",
        )
        for index in range(25)
    ]

    db_session.add_all(messages)
    db_session.flush()

    result = get_section_messages(
        db_session,
        project.id,
        section.id,
    )

    assert len(result) == 25


@pytest.mark.parametrize("limit", [0, -1])
def test_get_section_messages_rejects_non_positive_limit(
    db_session,
    project_with_sections,
    limit,
):
    project = project_with_sections
    section = project.sections[0]

    with pytest.raises(
        ValueError,
        match="The message limit must be positive.",
    ):
        get_section_messages(
            db_session,
            project.id,
            section.id,
            limit=limit,
        )
