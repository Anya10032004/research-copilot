def upgrade():

    with op.batch_alter_table("user") as batch_op:
        batch_op.add_column(
            sa.Column(
                "drive_folder_id",
                sa.String(length=255),
                nullable=True
            )
        )

    with op.batch_alter_table("paper") as batch_op:
        batch_op.add_column(
            sa.Column(
                "drive_file_id",
                sa.String(length=255),
                nullable=True
            )
        )